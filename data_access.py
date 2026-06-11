
class TaskRepository:

    def __init__(self):
        # task list
        self.task_list = []

    def save_task(self, task_dict):
        """Appends a single task"""
        self.task_list.append(task_dict)

    def get_tasks(self):
        """Returns the list of currently stored tasks."""
        return self.task_list

    def save_all_tasks(self, updated_list):
        """Overwrites the storage list with updated records."""
        self.task_list = updated_list
