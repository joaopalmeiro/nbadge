import unittest
from unittest.mock import patch

from click.testing import CliRunner

from nbadge.cli import main


class NotebookBadgeTests(unittest.TestCase):
    @patch("nbadge.cli.pyperclip.copy")
    def test_nbviewer_in_output_and_clipboard(self, copy):
        for path in (
            "feedzai/feedzai-altair-theme/blob/master/demo.ipynb",
            "example/repo/blob/main/docs/Example%20Notebook.ipynb",
        ):
            with self.subTest(path=path):
                copy.reset_mock()
                result = CliRunner().invoke(main, ["https://github.com/" + path])
                self.assertEqual(result.exit_code, 0, result.output)
                copy.assert_called_once()
                badges = copy.call_args[0][0]
                self.assertIn(badges, result.output)
                self.assertEqual(
                    badges.count("](https://nbviewer.org/github/" + path + ")"), 1
                )
                for label in ("Binder", "Open In Colab", "Deepnote"):
                    self.assertIn("[![" + label + "]", badges)
