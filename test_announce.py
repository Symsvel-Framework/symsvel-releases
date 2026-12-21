import unittest
from unittest.mock import patch
from pathlib import Path
from tempfile import TemporaryDirectory
import announce as a


class Tests(unittest.TestCase):
    def test_versions(self):
        self.assertEqual(a.stable(["v1.10.0", "1.9.9", "2.0.0-beta", "bad"]), "1.10.0")
        self.assertIsNone(a.stable(["dev", "v2.0.0-rc1"]))

    @patch("announce.subprocess.run")
    @patch("announce.gh", return_value="")
    def test_cycle(self, gh, run):
        with TemporaryDirectory() as d, patch.object(a, "STATE", Path(d)/"versions.json"), patch.object(a, "REPOS", ["core"]):
            with patch.object(a, "tags", return_value=["v1.0.0"]):
                a.main()
                a.main()
                gh.assert_not_called()
            gh.side_effect = ['[{"tag_name":"v1.0.1","body":"Migration requise","draft":false,"prerelease":false}]', "", ""]
            with patch.object(a, "tags", return_value=["v1.0.1"]):
                a.main()
                a.main()
                self.assertEqual(gh.call_count, 3)
                self.assertEqual(gh.call_args.args[:2], ("release", "create"))
                self.assertIn("Migration requise", gh.call_args.args[-1])
                self.assertIn("1.0.0 → [1.0.1]", gh.call_args.args[-1])
