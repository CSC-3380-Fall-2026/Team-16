# test_directory_search.py
# Tests for directory_search.py. Uses the same small good data set as the
# validator tests so the results don't change when we update the real data.
#
# Run from the root of the repo:
#   python -m unittest discover -s tools

import json
import os
import shutil
import tempfile
import unittest

from directory_search import search, squash
from test_validate_data import make_good_data


class TestDirectorySearch(unittest.TestCase):

    def setUp(self):
        self.folder = tempfile.mkdtemp()
        self.data = make_good_data()
        # Give the class a schedule so we can check the time shows up
        self.data["courses.json"][0].update({"Instructor": "Test Person", "MeetingDays": "TR", "StartTime": "12:00", "EndTime": "13:20"})
        self.write_files()

    def tearDown(self):
        shutil.rmtree(self.folder)

    def write_files(self):
        """Writes self.data into the temp folder as JSON files."""
        for file_name, rows in self.data.items():
            with open(os.path.join(self.folder, file_name), "w") as file:
                json.dump(rows, file)

    def test_squash(self):
        self.assertEqual(squash("PFT_12-00 A"), "pft1200a")

    def test_room_id_without_spaces(self):
        # "pft1200" should find PFT 1200 just like the panel does
        self.assertEqual(search("pft1200", self.folder), [("Room", "PFT 1200", "PFT_1200")])


    def test_search_with_extra_whitespace(self):
        self.assertEqual(search(" pft1200 ", self.folder), [("Room", "PFT 1200", "PFT_1200")])

    def test_search_is_case_insensitive(self):
        self.assertEqual(
            search("PFT1200", self.folder),
            [("Room", "PFT 1200", "PFT_1200")]
        )

    def test_class_by_title_shows_time(self):
        results = search("object-oriented", self.folder)
        self.assertEqual(results, [("Class", "CSC 3380 - Object-Oriented Design (TR 12:00-13:20)", "PFT_1200")])

    def test_professor_finds_office_and_classes(self):
        # The professor teaches the class, so both show up, and both point at real rooms
        kinds = [(kind, room_id) for kind, _, room_id in search("test person", self.folder)]
        self.assertEqual(kinds, [("Class", "PFT_1200"), ("Professor", "PFT_3325")])

    def test_department(self):
        self.assertEqual(search("test department", self.folder),
                         [("Department", "Test Department - Department Office", "PFT_3325")])

    def test_result_fields(self):
        # Results have names for each part, so you don't have to remember the order
        result = search("pft1200", self.folder)[0]
        self.assertEqual((result.kind, result.label, result.room_id), ("Room", "PFT 1200", "PFT_1200"))
        self.assertEqual(str(result), "Room       PFT 1200  ->  PFT_1200")

    def test_blank_and_no_match(self):
        self.assertEqual(search("   ", self.folder), [])
        self.assertEqual(search("nothing like this", self.folder), [])

    def test_search_with_special_characters(self):
        self.assertEqual(search("!!!", self.folder), [])
        self.assertEqual(search("@@@", self.folder), [])

    def test_missing_file(self):
        os.remove(os.path.join(self.folder, "faculty.json"))
        self.assertEqual(search("1200", self.folder), [])

    def test_main_without_search_term(self):
        import sys
        from unittest.mock import patch
        from io import StringIO
        from directory_search import main

        output = StringIO()
        with patch.object(sys, "argv", ["directory_search.py"]), \
             patch("sys.stdout", output):
            self.assertEqual(main(), 1)

        self.assertIn("Usage:", output.getvalue())

    def test_main_with_no_results(self):
        import sys
        from unittest.mock import patch
        from io import StringIO
        from directory_search import main

        output = StringIO()
        with patch.object(sys, "argv", ["directory_search.py", "notfound"]), \
             patch("sys.stdout", output), \
             patch("directory_search.load_file", side_effect=[
                 self.data["rooms.json"],
                 self.data["courses.json"],
                 self.data["faculty.json"],
                 self.data["departments.json"]
             ]):
            self.assertEqual(main(), 0)

        self.assertIn("Nothing found", output.getvalue())

    def test_main_with_results(self):
        import sys
        from unittest.mock import patch
        from io import StringIO
        from directory_search import main

        output = StringIO()
        with patch.object(sys, "argv", ["directory_search.py", "pft1200"]), \
             patch("sys.stdout", output), \
             patch("directory_search.load_file", side_effect=[
                 self.data["rooms.json"],
                 self.data["courses.json"],
                 self.data["faculty.json"],
                 self.data["departments.json"]
             ]):
            self.assertEqual(main(), 0)

        self.assertIn("PFT 1200", output.getvalue())
        self.assertIn("1 result(s)", output.getvalue())


    def test_missing_room_field(self):
        self.data["rooms.json"][0].pop("DisplayName")
        self.write_files()

        with self.assertRaises(KeyError):
            search("1200", self.folder)


if __name__ == "__main__":
    unittest.main()
