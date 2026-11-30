"""Regression tests for Cobbled Horizon validation tooling."""

from __future__ import annotations

import contextlib
import copy
import io
import json
import pathlib
import sys
import tempfile
import tomllib
import unittest
import warnings
import zipfile
from unittest.mock import patch

from pack_fixtures import ROOT, load_script
import distribution


release_metadata = load_script("release_metadata")
permission_seed = load_script("permission_seed")
discord_journal = load_script("discord_journal")
check_pack = load_script("check_pack")
readiness = load_script("check_target_readiness")
validate_mrpack = load_script("validate_mrpack")


class PackSourceTests(unittest.TestCase):
    def test_repository_passes_source_validation(self) -> None:
        errors, summary = check_pack.validate()
        self.assertEqual([], errors)
        self.assertEqual(29, summary.baseline_selected)
        self.assertEqual(7, summary.baseline_dependencies)
        self.assertEqual(4, summary.staged_selected)
        self.assertEqual(1, summary.staged_dependencies)
        self.assertEqual(6, summary.future_candidates)
        self.assertGreater(
            summary.indexed_files,
            summary.baseline_selected + summary.baseline_dependencies,
        )

    def test_source_entrypoint_rejects_stale_or_malformed_distribution_records(self) -> None:
        original_load = distribution.load
        for variant in ("missing pin", "stale identity", "missing text", "bad schema"):
            with self.subTest(variant=variant):
                def load(path):
                    data = original_load(path)
                    if path == ROOT / "distribution/permissions.toml":
                        data = copy.deepcopy(data)
                        if variant == "missing pin":
                            data["components"] = data["components"][1:]
                        elif variant == "stale identity":
                            data["components"][0]["metafile_sha256"] = "0" * 64
                        elif variant == "missing text":
                            data["components"][0]["texts"] = ["0" * 64]
                        else:
                            data["schema"] = 999
                    return data
                with patch.object(distribution, "load", side_effect=load):
                    errors, _ = check_pack.validate()
                self.assertTrue(any(error.startswith("distribution:") for error in errors), errors)
        errors, _ = check_pack.validate()
        self.assertEqual([], errors)  # Unresolved rights are valid source data, not public clearance.

    def test_friends_and_family_policy_is_pinned(self) -> None:
        waystones = json.loads((ROOT / "config/sswaystones.json").read_text())
        self.assertEqual(2, waystones["xp_cost"])
        self.assertEqual(2_147_483_647, waystones["cross_dimension_xp_cost"])
        self.assertEqual(30, waystones["combat_cooldown"])
        self.assertIs(True, waystones["pve_combat"])
        self.assertEqual(10, waystones["waystone_limit"])

        backups = json.loads((ROOT / "config/justenoughbackups.json").read_text())
        self.assertEqual(4, backups["commandPermissionLevel"])

        resource_pack = json.loads((ROOT / "config/polymer/resource-pack.json").read_text())
        self.assertEqual([], resource_pack["include_zips"])

        trims = json.loads((ROOT / "config/naturally_trimmed.json5").read_text())
        self.assertIs(True, trims["trim_filtering"]["vanilla_only"])
        self.assertEqual(75, trims["trim_mobs"]["no_trims_chance"])
        self.assertEqual(35, trims["trim_mobs"]["trim_chance"])
        self.assertEqual(15, trims["trim_loot_tables"]["trim_chance"])
        self.assertEqual({"trim_chance": 10, "min_level": 3}, trims["trim_trades"])

        rain = tomllib.loads((ROOT / "config/cropsloverain.toml").read_text())
        self.assertEqual(10, rain["individual"]["crops_custom_speed"])
        self.assertEqual(15, rain["individual"]["sapling_custom_speed"])
        self.assertEqual(0, rain["individual"]["bamboo_custom_speed"])
        self.assertIs(False, rain["debug"]["halt_regular_growth"])

        expected_pins = {
            "naturally-trimmed.pw.toml": ("hHVaPgFK", "h3K7LsVB"),
            "crops-love-rain.pw.toml": ("cRci7UZp", "2wR3dP9w"),
            "forge-config-api-port.pw.toml": ("ohNO6lps", "JpKvrr9J"),
        }
        for filename, (project_id, version_id) in expected_pins.items():
            with self.subTest(filename=filename):
                metadata = tomllib.loads((ROOT / "mods" / filename).read_text())
                self.assertEqual("server", metadata["side"])
                self.assertIs(True, metadata["pin"])
                self.assertEqual(project_id, metadata["update"]["modrinth"]["mod-id"])
                self.assertEqual(version_id, metadata["update"]["modrinth"]["version"])

        properties = {}
        for line in (ROOT / "server.properties.example").read_text().splitlines():
            if line and not line.startswith("#"):
                key, value = line.split("=", 1)
                properties[key] = value
        self.assertEqual("true", properties["pvp"])
        self.assertEqual("16", properties["spawn-protection"])
        self.assertEqual("4", properties["op-permission-level"])

    def test_slashloot_exact_pin_without_config_override(self) -> None:
        metadata = tomllib.loads((ROOT / "mods/slashloot.pw.toml").read_text())
        self.assertEqual("server", metadata["side"])
        self.assertIs(True, metadata["pin"])
        self.assertEqual({"mod-id": "mRZVkEL7", "version": "fCGypkiQ"}, metadata["update"]["modrinth"])
        self.assertEqual("320f12444d1c7aac8efb203357e6fd93a78363acfbe44f34b68c9b14d8bb8ea599e661ad4266d42824941276fd35020065823ba6971a5c4128144fc9d0c8e8c0", metadata["download"]["hash"])
        collection = tomllib.loads((ROOT / "collection.toml").read_text())
        api = next(item for item in collection["selected"] if item["project-id"] == "P7dR8mSH")
        self.assertIn("SlashLoot", api["also-required-by"])
        self.assertFalse((ROOT / "config/slashloot.json").exists())
        index = tomllib.loads((ROOT / "index.toml").read_text())
        self.assertNotIn("config/slashloot.json", {item["file"] for item in index["files"]})

    def test_ourdiscount_selection_and_explicit_kotlin_dependency(self) -> None:
        metadata = tomllib.loads((ROOT / "mods/ourdiscount.pw.toml").read_text())
        self.assertEqual("server", metadata["side"])
        self.assertIs(True, metadata["pin"])
        self.assertEqual({"mod-id": "NkCzh5Pg", "version": "gMWXzRMr"}, metadata["update"]["modrinth"])
        self.assertEqual("3da34f5e83d842751fdfd73799e020a805d71dbd7d3f4bb5623fe883620a143336e4fb3a84cbe68068ea8a685b22986bb4b0dc4858f09f62a9de100ac7e7a1e3", metadata["download"]["hash"])
        kotlin = tomllib.loads((ROOT / "mods/fabric-language-kotlin.pw.toml").read_text())
        self.assertEqual("server", kotlin["side"])
        self.assertIs(True, kotlin["pin"])
        self.assertEqual({"mod-id": "Ha28R6CL", "version": "SKW1BTL3"}, kotlin["update"]["modrinth"])
        self.assertEqual("7fb475c4a7e7bdf8d0aca4b5798a58a354c51443d5b1fbde3e8cf34dfbf7191ef4238b5f07d08ec9490ec180b371624523326c3ad45d4ed2b2be541de9407e5d", kotlin["download"]["hash"])
        self.assertFalse((ROOT / "mods/simple-shared-villager-discounts.pw.toml").exists())
        self.assertFalse((ROOT / "mods/shared-villager-discounts.pw.toml").exists())
        collection = tomllib.loads((ROOT / "collection.toml").read_text())
        self.assertIn("P7dR8mSH", {item["project-id"] for item in collection["selected"]})
        api = next(item for item in collection["selected"] if item["project-id"] == "P7dR8mSH")
        self.assertIn("OurDiscount", api["also-required-by"])
        dependency = next(item for item in collection["resolved-dependency"] if item["project-id"] == "Ha28R6CL")
        self.assertEqual(["OurDiscount"], dependency["required-by"])
        self.assertNotIn("PP9Ug9tp", {item["project-id"] for item in collection["selected"]})
        self.assertNotIn("curseforge:1749406", {item["project-id"] for item in collection["selected"]})

    def test_moog_structure_policy_is_pinned(self) -> None:
        config = json.loads((ROOT / "config/moogs_structures.json").read_text())
        self.assertEqual(1.0, config["spacing"]["universal_multiplier"])
        self.assertEqual({"mos": 3.0, "mss": 2.0}, config["spacing"]["per_mod"])
        self.assertEqual({}, config["spacing"]["per_structure"])

        mos = tomllib.loads((ROOT / "mods/mos-moogs-ocean-structures.pw.toml").read_text())
        self.assertEqual("server", mos["side"])
        self.assertIs(True, mos["pin"])
        self.assertEqual("ZKBkklMv", mos["update"]["modrinth"]["mod-id"])
        self.assertEqual("QfMITqh9", mos["update"]["modrinth"]["version"])

    def test_epic_village_placement_policy_is_pinned_and_indexed(self) -> None:
        relative = (
            "config/cristellib/mr_epic_structuresvillagesstandaloneedition/"
            "structure_placement_config.json5"
        )
        config = json.loads((ROOT / relative).read_text(encoding="utf-8"))
        self.assertEqual({
            "epic:villages": {
                "salt": 50387312,
                "spacing": 80,
                "separation": 22,
                "frequency": 1.0,
            },
        }, config)
        index = tomllib.loads((ROOT / "index.toml").read_text(encoding="utf-8"))
        self.assertIn(relative, [entry["file"] for entry in index["files"]])

    def test_version_line_and_selected_replacements(self) -> None:
        collection = tomllib.loads((ROOT / "collection.toml").read_text())
        selected = {entry["project-id"] for entry in collection["selected"]}
        self.assertTrue({"ujZZZb4P", "HSfsxuTo", "rYocd2LE"} <= selected)
        self.assertTrue({"ptis34fZ", "aKCwCJlY", "LbGT0kSV"}.isdisjoint(selected))
        self.assertFalse((ROOT / "mods/structory.pw.toml").exists())
        fabric_api = next(entry for entry in collection["selected"] if entry["project-id"] == "P7dR8mSH")
        self.assertIn("Explorify", fabric_api["also-required-by"])
        explorify = tomllib.loads((ROOT / "mods/explorify.pw.toml").read_text())
        self.assertEqual("Explorify v1.6.6.mod.jar", explorify["filename"])
        self.assertEqual("server", explorify["side"])
        self.assertIs(True, explorify["pin"])
        self.assertEqual({"mod-id": "HSfsxuTo", "version": "oyrAnNG8"}, explorify["update"]["modrinth"])
        self.assertEqual({
            "url": "https://cdn.modrinth.com/data/HSfsxuTo/versions/oyrAnNG8/Explorify%20v1.6.6.mod.jar",
            "hash-format": "sha512",
            "hash": "d4368c83b493c6fcf9b489cd91b4d1e468d695d099d9df3845a6fcee07ef58dc35074557d0108627b98c9941b1e6a6c0bcdbbcd121e8915514a21b91e9d38530",
        }, explorify["download"])
        errors = []
        with patch.object(check_pack, "load_toml", return_value={**collection, "minecraft": "26.2"}):
            check_pack.load_collection(errors, "26.3")
        self.assertIn("collection.toml target must match pack.toml Minecraft version and use Fabric", errors)

        pack = tomllib.loads((ROOT / "pack.toml").read_text())
        errors = []
        with patch.object(check_pack, "load_toml", return_value={**pack, "versions": {**pack["versions"], "minecraft": "26.2"}}):
            check_pack.validate_pack(errors)
        self.assertIn("pack.toml: pack version must be 26.2.MAJOR.MINOR.PATCH", errors)

    def test_shared_validation_accepts_both_targets_and_rejects_mismatch(self) -> None:
        original_load = check_pack.load_toml
        for target, other in (("26.2", "26.3"), ("26.3", "26.2")):
            for collection_target in (target, other, None, "26.x"):
                with self.subTest(target=target, collection_target=collection_target):
                    def load(path):
                        data = original_load(path)
                        if path == ROOT / "pack.toml":
                            return {**data, "version": f"{target}.0.1.0", "versions": {**data["versions"], "minecraft": target}}
                        if path == check_pack.COLLECTION_PATH:
                            return {**data, "minecraft": collection_target}
                        return data
                    with patch.object(check_pack, "load_toml", side_effect=load):
                        errors, _ = check_pack.validate()
                    if collection_target == target:
                        self.assertEqual([], errors)
                    else:
                        self.assertIn("collection.toml target must match pack.toml Minecraft version and use Fabric", errors)

    def test_missing_malformed_target_and_missing_fabric_are_rejected(self) -> None:
        pack = tomllib.loads((ROOT / "pack.toml").read_text())
        for target in (None, "26.x", 26, "26.3\n"):
            versions = {"minecraft": target, "fabric": "0.20.1"}
            with self.subTest(versions=versions):
                errors = []
                with patch.object(check_pack, "load_toml", return_value={**pack, "versions": versions}):
                    check_pack.validate_pack(errors)
                self.assertIn("pack.toml: release Minecraft version must contain dotted numbers", errors)
        errors = []
        with patch.object(check_pack, "load_toml", return_value={**pack, "versions": {"minecraft": "26.3"}}):
            check_pack.validate_pack(errors)
        self.assertIn("pack.toml must pin a Fabric Loader version", errors)

    def test_collection_requires_fabric(self) -> None:
        collection = tomllib.loads((ROOT / "collection.toml").read_text())
        for target in ("26.2", "26.3"):
            errors = []
            with patch.object(check_pack, "load_toml", return_value={**collection, "minecraft": target, "loader": "neoforge"}):
                check_pack.load_collection(errors, target)
            self.assertIn("collection.toml target must match pack.toml Minecraft version and use Fabric", errors)

    def test_safe_relative_paths(self) -> None:
        self.assertTrue(check_pack.safe_relative("mods/lithium.pw.toml"))
        self.assertFalse(check_pack.safe_relative("../key.pem"))
        self.assertFalse(check_pack.safe_relative("/etc/passwd"))
        self.assertFalse(check_pack.safe_relative("mods\\bad.jar"))


class ReadinessTests(unittest.TestCase):
    def test_exact_target_and_loader_are_required(self) -> None:
        versions = [
            {"game_versions": ["26.2"], "loaders": ["fabric"], "version_type": "release"},
            {"game_versions": ["26.3"], "loaders": ["neoforge"], "version_type": "release"},
            {"game_versions": ["26.3"], "loaders": ["fabric"], "version_type": "beta"},
        ]
        self.assertEqual(1, len(readiness.compatible_versions(versions, "26.3", False)))
        self.assertEqual([], readiness.compatible_versions(versions, "26.3", True))


class MrpackTests(unittest.TestCase):
    def setUp(self) -> None:
        pack = tomllib.loads((ROOT / "pack.toml").read_text())
        self.minecraft = pack["versions"]["minecraft"]
        self.index = {
            "versionId": pack["version"],
            "formatVersion": 1,
            "game": "minecraft",
            "dependencies": {"minecraft": pack["versions"]["minecraft"], "fabric-loader": pack["versions"]["fabric"]},
            "files": [],
        }
        for path in sorted((ROOT / "mods").glob("*.pw.toml")):
            mod = tomllib.loads(path.read_text())
            self.index["files"].append({
                "path": "mods/" + mod["filename"],
                "hashes": {"sha1": "0" * 40, "sha512": mod["download"]["hash"]},
                "fileSize": 1,
                "downloads": [mod["download"]["url"]],
                "env": {"server": "required", "client": "unsupported"},
            })
        self.overrides = {
            "overrides/" + path.relative_to(ROOT).as_posix(): path.read_bytes()
            for directory in ("config", "squaremap")
            for path in (ROOT / directory).rglob("*") if path.is_file()
        }
        self.overrides.update({"overrides/" + name: data for name, data in distribution.notice_members(ROOT).items()})

    def run_archive(self, index: dict, overrides: dict[str, bytes]) -> tuple[int, str]:
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "test.mrpack"
            with zipfile.ZipFile(path, "w") as archive:
                archive.writestr("modrinth.index.json", json.dumps(index))
                for name, contents in overrides.items():
                    archive.writestr(name, contents)
            output = io.StringIO()
            with patch.object(sys, "argv", ["validate_mrpack.py", str(path), "--minecraft", self.minecraft]), contextlib.redirect_stdout(output):
                result = validate_mrpack.main()
            return result, output.getvalue()

    def assert_archive_rejected(self, index: dict, overrides: dict[str, bytes], message: str) -> None:
        result, output = self.run_archive(index, overrides)
        self.assertNotEqual(0, result, output)
        self.assertIn(message, output)

    def test_complete_server_archive_passes(self) -> None:
        result, output = self.run_archive(self.index, self.overrides)
        self.assertEqual(0, result, output)

    def test_wrong_release_version_is_rejected(self) -> None:
        self.assert_archive_rejected({**self.index, "versionId": "0.1.0"}, self.overrides, "versionId must match pack.toml")

    def test_missing_or_modified_config_is_rejected(self) -> None:
        key = "overrides/config/justenoughbackups.json"
        for label, overrides in (
            ("all missing", {}),
            ("one missing", {k: v for k, v in self.overrides.items() if k != key}),
            ("changed", {**self.overrides, key: b"{}"}),
        ):
            with self.subTest(label=label):
                self.assert_archive_rejected(self.index, overrides, "configuration override")

    def test_setup_overrides_are_required_byte_for_byte(self) -> None:
        relatives = [
            *sorted(permission_seed.SEED_PATHS),
            "config/cristellib/mss/structure_placement_config.json5",
            "config/cristellib/mss/structure_toggle_config.json5",
            "config/cristellib/hopobettermineshaft/structure_toggle_config.json5",
        ]
        for relative in relatives:
            key = "overrides/" + relative
            self.assertIn(key, self.overrides)
            for contents in (None, b"changed"):
                with self.subTest(relative=relative, contents=contents):
                    overrides = dict(self.overrides)
                    if contents is None:
                        del overrides[key]
                    else:
                        overrides[key] = contents
                    self.assert_archive_rejected(self.index, overrides, "configuration override")

    def test_indexed_runtime_policy_is_rejected(self) -> None:
        for relative in ("config/luckperms/users.json", "config/cobbled-horizon/extra.json", "mods/luckperms/luckperms-h2.mv.db"):
            with self.subTest(relative=relative), tempfile.TemporaryDirectory() as directory:
                root = pathlib.Path(directory)
                (root / "pack.toml").write_bytes((ROOT / "pack.toml").read_bytes())
                (root / "collection.toml").write_text("selected = []\nresolved-dependency = []\n")
                (root / "index.toml").write_text(f"[[files]]\nfile = {json.dumps(relative)}\n")
                target = root / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(b"private canary")
                errors = []
                validate_mrpack.validate_contract({**self.index, "files": []}, {"overrides/" + relative: b"private canary"}, root, errors)
                self.assertIn("unexpected source override: " + relative, errors)

    def test_incorrect_environment_is_rejected(self) -> None:
        for env in (None, {}, [], {"server": "optional", "client": "unsupported"}, {"server": "unsupported", "client": "required"}, {"server": "required", "client": "required"}):
            with self.subTest(env=env):
                index = copy.deepcopy(self.index)
                for entry in index["files"]:
                    entry["env"] = env
                self.assert_archive_rejected(index, self.overrides, "env")

    def test_wrong_loader_pin_is_rejected(self) -> None:
        self.index["dependencies"]["fabric-loader"] = "0.1.0"
        self.assert_archive_rejected(self.index, self.overrides, "dependencies must match pack.toml")

    def test_missing_mod_is_rejected(self) -> None:
        self.index["files"].pop()
        self.assert_archive_rejected(self.index, self.overrides, "missing baseline mod")

    def test_changed_mod_pin_is_rejected(self) -> None:
        for field in ("hash", "url"):
            with self.subTest(field=field):
                index = copy.deepcopy(self.index)
                if field == "hash":
                    index["files"][0]["hashes"]["sha512"] = "0" * 128
                else:
                    index["files"][0]["downloads"] = ["https://example.invalid/other.jar"]
                self.assert_archive_rejected(index, self.overrides, "must match the pinned mod")

    def test_staged_mod_or_extra_override_is_rejected(self) -> None:
        extra = copy.deepcopy(self.index["files"][0])
        extra["path"] = "mods/krypton.jar"
        self.assert_archive_rejected({**self.index, "files": self.index["files"] + [extra]}, self.overrides, "unexpected exported file")
        for name in ("overrides/config/slashloot.json", "overrides/staged/config/example.json", "server-overrides/config/justenoughbackups.json", "overrides/mods/krypton.jar", "overrides/config/floodgate/key.pem"):
            with self.subTest(name=name):
                reason = "must not bundle JARs" if name.endswith(".jar") else "unexpected archive entry"
                self.assert_archive_rejected(self.index, {**self.overrides, name: b"unexpected"}, reason)

    def test_duplicate_archive_paths_are_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "test.mrpack"
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", UserWarning)
                with zipfile.ZipFile(path, "w") as archive:
                    archive.writestr("modrinth.index.json", json.dumps(self.index))
                    archive.writestr("modrinth.index.json", "{}")
            with self.assertRaisesRegex(ValueError, "duplicate paths"):
                validate_mrpack.read_index(path)

    def test_manifest_alone_cannot_bypass_override_validation(self) -> None:
        with self.assertRaisesRegex(ValueError, "requires a .mrpack archive"):
            validate_mrpack.read_index(pathlib.Path("modrinth.index.json"))

    def test_safe_relative_paths(self) -> None:
        self.assertTrue(validate_mrpack.safe_relative("config/example.json"))
        self.assertFalse(validate_mrpack.safe_relative("../../escape"))
        self.assertFalse(validate_mrpack.safe_relative("C:\\escape"))

    def test_invalid_hash_is_rejected(self) -> None:
        entry = {
            "path": "mods/example.jar",
            "hashes": {"sha1": "bad", "sha512": "bad"},
            "fileSize": 1,
            "downloads": ["https://example.invalid/example.jar"],
            "env": {"server": "required", "client": "unsupported"},
        }
        errors: list[str] = []
        path, environment = validate_mrpack.validate_entry(entry, 0, errors)
        self.assertEqual("mods/example.jar", path)
        self.assertEqual("required", environment)
        self.assertEqual(2, len(errors))


if __name__ == "__main__":
    unittest.main()
