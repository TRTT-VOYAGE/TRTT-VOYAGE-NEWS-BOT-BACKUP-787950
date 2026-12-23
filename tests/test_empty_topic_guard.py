import os
import runpy
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest.mock import patch


MAIN = Path(__file__).resolve().parents[1] / "main.py"


class EmptyTopicGuardTests(unittest.TestCase):
    def run_main_with_topics(self, topics):
        config = types.SimpleNamespace(
            TOPICS=topics,
            MARKER="test-marker",
            AFFILIATE_SERVICES=[],
        )
        with tempfile.TemporaryDirectory() as working_dir:
            previous_dir = os.getcwd()
            try:
                os.chdir(working_dir)
                with patch.dict(sys.modules, {"config": config}):
                    with self.assertRaises(SystemExit) as raised:
                        runpy.run_path(str(MAIN), run_name="__main__")
                self.assertFalse(Path("seen_guidelines.json").exists())
            finally:
                os.chdir(previous_dir)
        return str(raised.exception)

    def test_empty_topic_list_exits_with_clear_message(self):
        message = self.run_main_with_topics([])
        self.assertEqual(message, "No news topics configured in config.TOPICS.")

    def test_all_filtered_topics_exit_without_fallback(self):
        message = self.run_main_with_topics([
            {"title": "PART-draft", "summary": "draft", "content": "draft"}
        ])
        self.assertEqual(
            message,
            "No eligible news topics remain after filtering PART- entries.",
        )


if __name__ == "__main__":
    unittest.main()
