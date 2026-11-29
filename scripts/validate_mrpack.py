#!/usr/bin/env python3
"""Validate a Modrinth .mrpack and its server-side contract."""

from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re
import stat
import tomllib
import zipfile

from permission_seed import is_pack_override
from pin_identity import pin_identity

ROOT = pathlib.Path(__file__).resolve().parents[1]
HEX_LENGTHS = {"sha1": 40, "sha512": 128}
VALID_ENVIRONMENTS = {"required", "optional", "unsupported"}


def safe_relative(path: str) -> bool:
    return bool(path) and not any(char in path for char in "\\:\x00") and all(
        part not in ("", ".", "..") for part in path.split("/"))


def load_toml(path: pathlib.Path) -> dict:
    with path.open("rb") as handle:
        return tomllib.load(handle)


def mod_payload(source_root: pathlib.Path, relative: str, errors: list[str]) -> tuple[str, str]:
    mod = load_toml(source_root / relative)
    if mod.get("side") != "server":
        errors.append(f"validator requires server-only pins: {relative}")
    if mod["download"]["hash-format"] != "sha512":
        errors.append(f"validator requires SHA-512 pins: {relative}")
    filename = mod["filename"]
    if not safe_relative(filename) or "/" in filename:
        raise ValueError(f"unsafe mod filename: {relative}")
    return "mods/" + filename, mod["download"]["hash"]


def payload_hashes(source_root: pathlib.Path, errors: list[str]) -> dict[str, str]:
    """Derive the complete server payload, including deterministic notices."""
    expected_hashes: dict[str, str] = {}
    for entry in load_toml(source_root / "index.toml")["files"]:
        relative = entry["file"]
        if not safe_relative(relative):
            raise ValueError(f"unsafe source path: {relative}")
        if entry.get("metafile"):
            if pathlib.PurePosixPath(relative).parent != pathlib.PurePosixPath("mods"):
                raise ValueError(f"unexpected mod metadata path: {relative}")
            target, digest = mod_payload(source_root, relative, errors)
        else:
            if not is_pack_override(relative):
                errors.append(f"unexpected source override: {relative}")
            target = relative
            digest = hashlib.sha512((source_root / relative).read_bytes()).hexdigest()
        if target in expected_hashes:
            errors.append(f"duplicate source target: {target}")
        expected_hashes[target] = digest

    for directory in ("config", "squaremap"):
        for config in (source_root / directory).rglob("*"):
            if config.is_file() and config.relative_to(source_root).as_posix() not in expected_hashes:
                errors.append(f"source config is not indexed: {config.relative_to(source_root)}")
    from distribution import notice_members
    for name, data in notice_members(source_root).items():
        if name in expected_hashes:
            errors.append(f"duplicate generated target: {name}")
        expected_hashes[name] = hashlib.sha512(data).hexdigest()
    return expected_hashes


def read_index(source: pathlib.Path) -> tuple[dict, dict[str, bytes]]:
    if source.suffix.lower() != ".mrpack":
        raise ValueError("validation requires a .mrpack archive, including its configuration overrides")
    with zipfile.ZipFile(source) as archive:
        names = archive.namelist()
        if len(names) != len(set(names)):
            raise ValueError("archive contains duplicate paths")
        if any(name.lower().endswith(".jar") for name in names):
            raise ValueError("metadata-only .mrpack must not bundle JARs")
        for entry in archive.infolist():
            kind = stat.S_IFMT(entry.external_attr >> 16)
            expected = stat.S_IFDIR if entry.is_dir() else stat.S_IFREG
            if not safe_relative(entry.filename.removesuffix("/")) or kind not in (0, expected):
                raise ValueError("unsafe archive entry path/type: " + entry.filename)
        contents = {name: archive.read(name) for name in names}
        return json.loads(contents["modrinth.index.json"]), contents


def validate_entry(entry: object, position: int, errors: list[str]) -> tuple[str | None, str | None]:
    if not isinstance(entry, dict):
        errors.append(f"files[{position}] is not an object")
        return None, None
    path = entry.get("path")
    if not isinstance(path, str) or not safe_relative(path):
        errors.append(f"files[{position}] has unsafe path {path!r}")
        return None, None
    hashes = entry.get("hashes")
    if not isinstance(hashes, dict):
        errors.append(f"{path}: hashes object is missing")
        hashes = {}
    for algorithm, length in HEX_LENGTHS.items():
        value = hashes.get(algorithm)
        if not isinstance(value, str) or not re.fullmatch(rf"[0-9a-fA-F]{{{length}}}", value):
            errors.append(f"{path}: {algorithm} must be {length} hexadecimal characters")
    if not isinstance(entry.get("fileSize"), int) or entry["fileSize"] < 0:
        errors.append(f"{path}: fileSize must be a non-negative integer")
    downloads = entry.get("downloads")
    if not isinstance(downloads, list) or not downloads or not all(isinstance(url, str) and url.startswith("https://") for url in downloads):
        errors.append(f"{path}: downloads must contain HTTPS URLs")
    environment = entry.get("env")
    if not isinstance(environment, dict):
        errors.append(f"{path}: env must explicitly require the server and exclude the client")
        return path, None
    server_environment = environment.get("server")
    if not isinstance(server_environment, str) or server_environment not in VALID_ENVIRONMENTS:
        errors.append(f"{path}: invalid env.server value {server_environment!r}")
    if server_environment != "required" or environment.get("client") != "unsupported":
        errors.append(f"{path}: expected env.server='required' and env.client='unsupported'")
    return path, server_environment


def validate_contract(index: dict, archive_files: dict[str, bytes], source_root: pathlib.Path, errors: list[str]) -> None:
    """Compare the export with the repository's pins and indexed overrides."""
    pack = tomllib.loads((source_root / "pack.toml").read_text(encoding="utf-8"))
    if index.get("versionId") != pack["version"]:
        errors.append("versionId must match pack.toml")
    expected_dependencies = {
        "minecraft": pack["versions"]["minecraft"],
        "fabric-loader": pack["versions"]["fabric"],
    }
    if index.get("dependencies") != expected_dependencies:
        errors.append(f"dependencies must match pack.toml exactly: {expected_dependencies}")

    collection = tomllib.loads((source_root / "collection.toml").read_text(encoding="utf-8"))
    project_ids = {entry["project-id"] for key in ("selected", "resolved-dependency") for entry in collection[key]}
    expected_mods = {}
    found_projects = set()
    for path in sorted((source_root / "mods").glob("*.pw.toml")):
        metadata = tomllib.loads(path.read_text(encoding="utf-8"))
        project_id, _ = pin_identity(metadata)
        target = "mods/" + metadata["filename"]
        if project_id in found_projects or target in expected_mods:
            errors.append(f"duplicate source mod: {path.name}")
        found_projects.add(project_id)
        expected_mods[target] = metadata
    if found_projects != project_ids:
        errors.append("source mod metadata must match collection.toml")

    actual_mods = {entry["path"]: entry for entry in index.get("files", []) if isinstance(entry, dict) and isinstance(entry.get("path"), str)}
    for path in sorted(expected_mods.keys() - actual_mods.keys()):
        errors.append(f"missing baseline mod: {path}")
    for path in sorted(actual_mods.keys() - expected_mods.keys()):
        errors.append(f"unexpected exported file: {path}")
    for path in sorted(expected_mods.keys() & actual_mods.keys()):
        expected = expected_mods[path]["download"]
        actual = actual_mods[path]
        hashes = actual.get("hashes")
        if not isinstance(hashes, dict) or hashes.get("sha512") != expected["hash"]:
            errors.append(f"{path}: SHA-512 must match the pinned mod")
        if actual.get("downloads") != [expected["url"]]:
            errors.append(f"{path}: download URL must match the pinned mod")

    source_index = tomllib.loads((source_root / "index.toml").read_text(encoding="utf-8"))
    expected_overrides = {}
    for entry in source_index["files"]:
        if entry.get("metafile"):
            continue
        relative = entry["file"]
        if not safe_relative(relative) or not is_pack_override(relative):
            errors.append(f"unexpected source override: {relative}")
            continue
        expected_overrides["overrides/" + relative] = (source_root / relative).read_bytes()
    # Also catch configs omitted from the source index, so refresh cannot silently
    # drop a required configuration from the exported contract.
    for directory in ("config", "squaremap"):
        for path in (source_root / directory).rglob("*"):
            if path.is_file():
                relative = path.relative_to(source_root).as_posix()
                if "overrides/" + relative not in expected_overrides:
                    errors.append(f"source config is not indexed: {relative}")
    from distribution import notice_members
    expected_overrides.update({"overrides/" + name: data for name, data in notice_members(source_root).items()})
    allowed = {"modrinth.index.json", *expected_overrides}
    allowed_directories = {"overrides/"}
    for path in expected_overrides:
        allowed_directories.update(str(parent) + "/" for parent in pathlib.PurePosixPath(path).parents if str(parent) != ".")
    for path in sorted(archive_files.keys() - allowed - allowed_directories):
        errors.append(f"unexpected archive entry: {path}")
    for path, expected in expected_overrides.items():
        if path not in archive_files:
            errors.append(f"missing configuration override: {path}")
        elif archive_files[path] != expected:
            errors.append(f"configuration override differs from source: {path}")


def validate_index(index: dict, archive_files: dict[str, bytes], minecraft: str, loader: str, source_root: pathlib.Path = ROOT) -> tuple[list[str], list[str], list[dict]]:
    errors: list[str] = []
    warnings: list[str] = []
    required_server_files: list[dict] = []
    if not isinstance(index, dict):
        return ["modrinth.index.json must be an object"], warnings, required_server_files
    if index.get("formatVersion") != 1:
        errors.append("formatVersion must be 1")
    if index.get("game") != "minecraft":
        errors.append("game must be 'minecraft'")
    dependencies = index.get("dependencies", {})
    if not isinstance(dependencies, dict):
        dependencies = {}
    if dependencies.get("minecraft") != minecraft:
        errors.append(f"Minecraft dependency must be {minecraft!r}")
    if not dependencies.get(f"{loader}-loader"):
        errors.append(f"dependencies.{loader}-loader must pin a loader version")
    files = index.get("files")
    if not isinstance(files, list) or not files:
        errors.append("files must be a non-empty array")
        files = []
    seen: set[str] = set()
    for position, entry in enumerate(files):
        path, server_environment = validate_entry(entry, position, errors)
        if path is None:
            continue
        if path in seen:
            errors.append(f"duplicate file path: {path}")
        seen.add(path)
        if server_environment == "required":
            required_server_files.append(entry)
        elif server_environment == "optional":
            warnings.append(f"optional server file requires an explicit deployment decision: {path}")
        elif path.startswith("mods/"):
            warnings.append(f"client-only mod excluded from server: {path}")
    if not required_server_files:
        errors.append("pack must contain required server mods")
    for name in archive_files:
        if not safe_relative(name.removesuffix("/")):
            errors.append(f"archive contains unsafe path: {name!r}")
    if not errors:
        validate_contract(index, archive_files, source_root, errors)
    return errors, warnings, required_server_files


def validate_stage(stage: pathlib.Path, entries: list[dict], errors: list[str]) -> None:
    for entry in entries:
        target = stage / pathlib.Path(*entry["path"].split("/"))
        if not target.is_file():
            errors.append(f"staged server file is missing: {entry['path']}")
            continue
        data = target.read_bytes()
        for algorithm in HEX_LENGTHS:
            actual = hashlib.new(algorithm, data).hexdigest()
            if actual != entry["hashes"][algorithm].lower():
                errors.append(f"staged server hash mismatch: {entry['path']} ({algorithm})")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pack", type=pathlib.Path)
    parser.add_argument("--minecraft", required=True)
    parser.add_argument("--loader", default="fabric")
    parser.add_argument("--stage", type=pathlib.Path)
    args = parser.parse_args()
    try:
        index, archive_files = read_index(args.pack)
        errors, warnings, required_server_files = validate_index(index, archive_files, args.minecraft, args.loader)
    except Exception as exc:
        print(f"ERROR: cannot validate pack: {exc}")
        return 2
    if args.stage and not errors:
        validate_stage(args.stage, required_server_files, errors)
    for warning in warnings:
        print(f"WARN: {warning}")
    for error in errors:
        print(f"ERROR: {error}")
    if errors:
        return 1
    print(f"PASS: metadata-only .mrpack; no bundled JARs; {len(required_server_files)} pinned server download(s); overrides and notices match source")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
