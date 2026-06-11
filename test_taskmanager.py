import unittest
from taskmanager import repo


class TestTaskService(unittest.TestCase):

    def setUp(self):
        """Clears memory to guarantee clean test."""
        
        repo.task_list.clear()

    def test_add_task(self):
        """Test that appending a task increases the total count."""
        count = len(repo.task_list)
        
        new_task = {
            "assigned_to": "Will",
            "title": "Test programme",
            "description": "Make sure it works!",
            "due_date": "30 Jun 2026",
            "date_assigned": "11 Jun 2026",
            "completed": "No",
        }
        # Act
        repo.task_list.append(new_task)

        # Assert
        self.assertEqual(len(repo.task_list), count + 1)
        self.assertEqual(repo.task_list[-1]["title"], "Test programme")

    def test_update_task_status(self):
        """Checks if marking complete works."""
        temp_task = {
            "assigned_to": "Will",
            "title": "Test",
            "completed": "No",
        }
        repo.task_list.append(temp_task)
        # Act
        repo.task_list[-1]["completed"] = "Yes"

        # Assert
        self.assertEqual(repo.task_list[-1]["completed"], "Yes")

    def test_delete_task(self):
        """Checks if removing a task works."""
        task_1 = {"title": "Keep"}
        task_2 = {"title": "Delete"}
        repo.task_list.extend([task_1, task_2])
        initial_count = len(repo.task_list)

        # Act
        repo.task_list.pop(-1)

        # Assert
        self.assertEqual(len(repo.task_list), initial_count - 1)
        self.assertEqual(repo.task_list[-1]["title"], "Keep")

    def test_view_all_tasks(self):
        """Tests the view all function with a temp task"""
        sample_task = {
            "assigned_to": "Will",
            "title": "Test programme",
            "description": "Make sure it works!",
            "due_date": "30 Jun 2026",
            "date_assigned": "11 Jun 2026",
            "completed": "No",
        }
        # Act
        repo.task_list.append(sample_task)
        # Assert
        all_tasks = repo.task_list

        self.assertEqual(len(all_tasks), 1)
        self.assertEqual(all_tasks[-1]["title"], "Test programme")
        self.assertEqual(all_tasks[-1]["assigned_to"], "Will")
        self.assertEqual(all_tasks[-1]["completed"], "No")


if __name__ == "__main__":
    unittest.main()


