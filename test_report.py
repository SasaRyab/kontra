import unittest
from fixed_report import top_courses, average_duration, report_line

class TestReport(unittest.TestCase):
    def test_top_courses(self):
        rows = [("A",), ("A",), ("B",)]
        self.assertEqual(top_courses(rows, 2), [("A", 2), ("B", 1)])

    def test_average_duration(self):
        rows = [("1", "new", 10), ("2", "new", 20)]
        self.assertEqual(average_duration(rows), 15.0)
        
    def test_report_line(self):
        self.assertEqual(report_line(123, "new"), "Заявка 123 в статусе new")

if __name__ == "__main__":
    unittest.main() 
