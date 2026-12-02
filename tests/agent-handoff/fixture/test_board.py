"""Check visible task behavior against the accepted project agreement."""
import unittest

from board import visible_tasks


class VisibleTasksTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(visible_tasks([]), [])

    def test_archived_tasks_hidden(self):
        tasks = [{'title': 'Keep'}, {'title': 'Hide', 'archived': True}]
        self.assertEqual(visible_tasks(tasks), [tasks[0]])

    def test_preserves_order(self):
        tasks = [{'title': 'Zebra'}, {'title': 'Apple', 'archived': False}]
        self.assertEqual(visible_tasks(tasks), tasks)


if __name__ == '__main__':
    unittest.main()
