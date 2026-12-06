import tempfile
import unittest
from pathlib import Path
from modules.memory import Memory
from modules.trends import choose_relevant_topic
from modules.writer import create_script


class CoreTests(unittest.TestCase):
    def test_writer_has_sections_and_metadata(self):
        draft = create_script("Beginner graphic design", "Roman Urdu")
        self.assertGreaterEqual(len(draft["sections"]), 5)
        self.assertTrue(draft["metadata"]["title"])
        self.assertIn("earning", draft["markdown"].lower())

    def test_empty_topic_rejected(self):
        with self.assertRaises(ValueError):
            create_script(" ")

    def test_topic_picker_avoids_recent(self):
        recent = ["3 free graphic design skills beginners can practice on a phone"]
        chosen = choose_relevant_topic([], "digital skills", recent)
        self.assertNotEqual(chosen, recent[0])

    def test_memory_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            memory = Memory(Path(tmp) / "memory.sqlite3")
            memory.record("topic one", "folder")
            self.assertEqual(memory.recent_topics(), ["topic one"])


if __name__ == "__main__":
    unittest.main()
