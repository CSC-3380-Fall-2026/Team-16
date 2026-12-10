# test_department_rooms.py
# Tests for department_rooms.py. Each test writes its own small courses.json
# to a temp folder so the results don't change when we update the real data.
#
# Run from the root of the repo:
#   python -m unittest discover -s tools

import json
import os
import shutil
import tempfile
import unittest

from department_rooms import get_department_room_ids


class TestDepartmentRooms(unittest.TestCase):

    def setUp(self) -> None:
        self.folder = tempfile.mkdtemp()

    def tearDown(self) -> None:
        shutil.rmtree(self.folder)

    def write_courses(self, courses: list[dict[str, str]]) -> None:
        """Writes the given courses into the temp folder as courses.json."""
        with open(os.path.join(self.folder, "courses.json"), "w") as file:
            json.dump(courses, file)

    def test_finds_department_rooms(self) -> None:
        self.write_courses([
            {"Name": "CSC_3380", "DepartmentId": "DEPT_CSE", "RoomId": "PFT_1200"},
            {"Name": "CSC_1351", "DepartmentId": "DEPT_CSE", "RoomId": "PFT_1240"},
            {"Name": "ME_2000", "DepartmentId": "DEPT_ME", "RoomId": "PFT_1100"},
        ])
        self.assertEqual(get_department_room_ids("DEPT_CSE", self.folder), ["PFT_1200", "PFT_1240"])

    def test_room_only_listed_once(self) -> None:
        # Two courses in the same room should still only highlight it once
        self.write_courses([
            {"Name": "CSC_3380", "DepartmentId": "DEPT_CSE", "RoomId": "PFT_1200"},
            {"Name": "CSC_1351", "DepartmentId": "DEPT_CSE", "RoomId": "PFT_1200"},
        ])
        self.assertEqual(get_department_room_ids("DEPT_CSE", self.folder), ["PFT_1200"])

    def test_unknown_department(self) -> None:
        self.write_courses([{"Name": "CSC_3380", "DepartmentId": "DEPT_CSE", "RoomId": "PFT_1200"}])
        self.assertEqual(get_department_room_ids("DEPT_NOPE", self.folder), [])

    def test_course_with_no_room(self) -> None:
        # A course missing its RoomId shouldn't end up as None in the list
        self.write_courses([
            {"Name": "CSC_3380", "DepartmentId": "DEPT_CSE"},
            {"Name": "CSC_1351", "DepartmentId": "DEPT_CSE", "RoomId": "PFT_1240"},
        ])
        self.assertEqual(get_department_room_ids("DEPT_CSE", self.folder), ["PFT_1240"])

    def test_missing_courses_file(self) -> None:
        # Nothing written to the folder, so there's no courses.json to load
        self.assertEqual(get_department_room_ids("DEPT_CSE", self.folder), [])

    def test_includes_offices(self) -> None:
        # The department office and faculty offices are department rooms too, not just classrooms
        self.write_courses([{"Name": "CSC_3380", "DepartmentId": "DEPT_CSE", "RoomId": "PFT_1200"}])
        files = {
            "faculty.json": [
                {"Name": "FAC_A", "DepartmentId": "DEPT_CSE", "OfficeRoomId": "PFT_3270C"},
                {"Name": "FAC_B", "DepartmentId": "DEPT_ME", "OfficeRoomId": "PFT_2100"},
            ],
            "departments.json": [
                {"Name": "DEPT_CSE", "OfficeRoomId": "PFT_3325"},
                {"Name": "DEPT_ME", "OfficeRoomId": "PFT_2200"},
            ],
        }
        for file_name, rows in files.items():
            with open(os.path.join(self.folder, file_name), "w") as file:
                json.dump(rows, file)
        self.assertEqual(get_department_room_ids("DEPT_CSE", self.folder), ["PFT_1200", "PFT_3270C", "PFT_3325"])


if __name__ == "__main__":
    unittest.main()
