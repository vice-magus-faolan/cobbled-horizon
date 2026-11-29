"""Canonical project/version keys for exact native packwiz source records."""
from __future__ import annotations

import re
from urllib.parse import urlsplit


def curseforge_ids(pin: dict) -> tuple[int, int]:
    """Native CurseForge IDs are positive integers, never strings or booleans."""
    values = (pin.get("project-id"), pin.get("file-id"))
    if any(type(value) is not int or value <= 0 for value in values):
        raise ValueError("CurseForge project-id/file-id must be positive native integers")
    return values


def project_key(value: object) -> str:
    """Keep existing Modrinth keys; namespace native CurseForge collection keys."""
    if not isinstance(value, str) or not value:
        raise ValueError("project identity must be a nonempty string")
    if ":" in value and re.fullmatch(r"curseforge:[1-9][0-9]*", value) is None:
        raise ValueError("invalid namespaced project identity")
    return value


def pin_identity(data: dict) -> tuple[str, str]:
    """Preserve Modrinth-primary supplemental CF metadata; reject ambiguity."""
    update = data.get("update", {})
    if not isinstance(update, dict) or not update or set(update) - {"modrinth", "curseforge"}:
        raise ValueError("pin requires supported native updater metadata")
    cf = curseforge_ids(update["curseforge"]) if "curseforge" in update else None
    if "modrinth" in update:
        pin = update["modrinth"]
        values = (pin.get("mod-id"), pin.get("version"))
        if any(not isinstance(value, str) or not value or ":" in value for value in values):
            raise ValueError("missing pinned Modrinth project/version ID")
        if cf and urlsplit(data.get("download", {}).get("url", "")).hostname != "cdn.modrinth.com":
            raise ValueError("ambiguous multiple-source pin: supplemental CF metadata requires a Modrinth download")
        return values
    if cf:
        host = urlsplit(data.get("download", {}).get("url", "")).hostname
        if host not in {"mediafilez.forgecdn.net", "edge.forgecdn.net", "media.forgecdn.net"}:
            raise ValueError("native CurseForge pin requires an original-host download")
        return "curseforge:" + str(cf[0]), str(cf[1])
    raise ValueError("missing pinned native project/version identity")
