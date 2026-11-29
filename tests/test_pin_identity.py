"""Native source identity and upstream-availability regressions."""
import copy
import io
import json
import unittest
from unittest.mock import patch
from pack_fixtures import load_script
from pin_identity import pin_identity, project_key
readiness = load_script("check_target_readiness")
branch_delta = load_script("branch_delta")

class PinIdentityTests(unittest.TestCase):
    def setUp(self):
        self.pin = {"name": "Owned fixture", "filename": "owned.jar", "pin": True,
                    "side": "server", "download": {"url": "https://mediafilez.forgecdn.net/files/1/2/owned.jar",
                    "hash-format": "sha512", "hash": "a" * 128},
                    "update": {"curseforge": {"project-id": 1749406, "file-id": 9218633}}}

    def test_native_curseforge_identity_and_delta(self):
        self.assertEqual(("curseforge:1749406", "9218633"), pin_identity(self.pin))
        key, record = branch_delta.pin_record(self.pin, "mods/owned.pw.toml")
        self.assertEqual("curseforge:1749406", key)
        self.assertEqual({key: value for key, value in self.pin.items() if key != "name"}, record["pin"])

    def test_malformed_native_ids_and_source_ambiguity_rejected(self):
        for field in ("project-id", "file-id"):
            for value in (0, -1, True, "1749406", 1.5, None):
                with self.subTest(field=field, value=value):
                    pin = copy.deepcopy(self.pin)
                    pin["update"]["curseforge"][field] = value
                    with self.assertRaises(ValueError): pin_identity(pin)
        self.pin["update"]["modrinth"] = {"mod-id": "12345678", "version": "abcdefgh"}
        with self.assertRaisesRegex(ValueError, "ambiguous"): pin_identity(self.pin)
        self.pin["download"]["url"] = "https://cdn.modrinth.com/data/12345678/versions/abcdefgh/owned.jar"
        self.assertEqual(("12345678", "abcdefgh"), pin_identity(self.pin))

    def test_original_host_and_namespace_are_enforced(self):
        for host in ("example.invalid", "mediafilez.forgecdn.net.example.invalid"):
            self.pin["download"]["url"] = "https://" + host + "/owned.jar"
            with self.assertRaises(ValueError): pin_identity(self.pin)
        for key in ("curseforge:0", "curseforge:01", "curseforge:-1", "other:123"):
            with self.assertRaises(ValueError): project_key(key)

class CurseForgeReadinessTests(unittest.TestCase):
    def file(self, identity, versions):
        return {"projectId": 1749406, "id": identity, "gameVersions": versions,
                "releaseType": 1, "displayName": str(identity)}

    def response(self, entries, total):
        return io.BytesIO(json.dumps({"data": entries, "pagination": {"totalCount": total}}).encode())

    def test_new_upstream_file_not_current_pin_establishes_readiness(self):
        pages = [self.response([self.file(9218633, ["Fabric", "26.3"]), self.file(9218631, ["Fabric", "26.3"])], 3),
                 self.response([self.file(9999999, ["Fabric", "26.4"])], 3)]
        with patch.object(readiness.urllib.request, "urlopen", side_effect=pages) as fetch:
            versions = readiness.fetch_versions("curseforge:1749406")
        self.assertEqual("9999999", readiness.compatible_versions(versions, "26.4", True)[0]["version_number"])
        self.assertEqual(2, fetch.call_count)
        self.assertIn("pageIndex=1", fetch.call_args_list[1].args[0].full_url)
        self.assertNotIn("/9218633", fetch.call_args_list[0].args[0].full_url)

    def test_wrong_project_and_incomplete_collection_fail_closed(self):
        wrong = self.file(1, ["Fabric", "26.3"])
        wrong["projectId"] = 9
        for response in (self.response([wrong], 1), self.response([], 1)):
            with patch.object(readiness.urllib.request, "urlopen", return_value=response):
                with self.assertRaises(ValueError): readiness.fetch_versions("curseforge:1749406")
