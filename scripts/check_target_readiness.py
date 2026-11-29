#!/usr/bin/env python3
"""Report whether every pinned project has a build for a target Minecraft version."""

from __future__ import annotations

import argparse
import json
import pathlib
import tomllib
import urllib.error
import urllib.request

from pin_identity import pin_identity

ROOT = pathlib.Path(__file__).resolve().parents[1]
USER_AGENT = "cobbled-horizon-readiness/0.1 (+https://github.com/vice-magus-faolan/cobbled-horizon)"


def load_metadata(directory: pathlib.Path, scope: str) -> list[tuple[str, str, str]]:
    projects: list[tuple[str, str, str]] = []
    for path in sorted(directory.glob("*.pw.toml")):
        with path.open("rb") as handle:
            data = tomllib.load(handle)
        projects.append((scope, data["name"], pin_identity(data)[0]))
    return projects


def load_projects(include_staged: bool) -> list[tuple[str, str, str]]:
    projects = load_metadata(ROOT / "mods", "baseline")
    if include_staged:
        projects.extend(load_metadata(ROOT / "staged/mods", "staged"))
    return projects


def fetch_curseforge_versions(native_id: str) -> list[dict]:
    """Inspect upstream availability, not just the currently pinned file."""
    result = []
    index = 0
    while index < 100:
        request = urllib.request.Request(
            f"https://www.curseforge.com/api/v1/mods/{native_id}/files?pageIndex={index}&pageSize=50&sort=dateCreated&sortDescending=true",
            headers={"User-Agent": USER_AGENT},
        )
        with urllib.request.urlopen(request, timeout=30) as response:
            page = json.load(response)
        for item in page["data"]:
            if item["projectId"] != int(native_id):
                raise ValueError("official CurseForge response differs from requested project")
            versions = item["gameVersions"]
            result.append({"game_versions": versions,
                           "loaders": ["fabric"] if "Fabric" in versions else [],
                           "version_type": {1: "release", 2: "beta", 3: "alpha"}[item["releaseType"]],
                           "version_number": item["displayName"]})
        index += 1
        if len(result) >= page["pagination"]["totalCount"]:
            return result
        if not page["data"]:
            raise ValueError("incomplete CurseForge file collection")
    raise ValueError("CurseForge file collection exceeds lookup bound")


def fetch_versions(project_id: str) -> list[dict]:
    if project_id.startswith("curseforge:"):
        return fetch_curseforge_versions(project_id.removeprefix("curseforge:"))
    request = urllib.request.Request(
        f"https://api.modrinth.com/v2/project/{project_id}/version",
        headers={"User-Agent": USER_AGENT},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def compatible_versions(versions: list[dict], target: str, release_only: bool) -> list[dict]:
    matches = []
    for version in versions:
        if target not in version.get("game_versions", []):
            continue
        if "fabric" not in version.get("loaders", []):
            continue
        if release_only and version.get("version_type") != "release":
            continue
        matches.append(version)
    return matches


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--minecraft", default="26.3", help="exact target version")
    parser.add_argument("--release-only", action="store_true", help="reject alpha and beta files")
    parser.add_argument("--baseline-only", action="store_true", help="omit staged candidates")
    args = parser.parse_args()

    missing: dict[str, list[str]] = {"baseline": [], "staged": []}
    for scope, name, project_id in load_projects(not args.baseline_only):
        try:
            versions = fetch_versions(project_id)
        except (OSError, ValueError, KeyError, TypeError) as exc:
            print(f"ERROR  [{scope}] {name}: lookup failed: {exc}")
            missing[scope].append(name)
            continue
        matches = compatible_versions(versions, args.minecraft, args.release_only)
        if not matches:
            print(f"WAIT   [{scope}] {name}: no matching Fabric {args.minecraft} file")
            missing[scope].append(name)
            continue
        selected = matches[0]
        print(f"READY  [{scope}] {name}: {selected['version_number']} ({selected['version_type']})")

    if missing["staged"]:
        print(f"\nSTAGED WAIT: {len(missing['staged'])} candidate file(s) are not ready")
    if missing["baseline"]:
        print(f"NOT READY: {len(missing['baseline'])} baseline project(s) block Minecraft {args.minecraft}")
        return 1
    print(f"READY: all baseline projects publish a Fabric {args.minecraft} file")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
