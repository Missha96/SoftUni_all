from project.task import Task


class Section:
    def __init__(self, name: str):
        self.name = name
        self.tasks: list[Task] = []

    def add_task(self, new_task: Task):
        if new_task in self.tasks:
            return f"Task is already in the section {self.name}"
        self.tasks.append(new_task)
        return f'Task {new_task.details()} is added to the section'
    def complete_task(self, task_name: str) -> str:
        task = next((t for t in self.tasks if t.name == task_name), None)
        if not task:
            return f"Could not find task with the name {task_name}"
        task.completed = True
        return f"Completed task {task_name}"

    def clean_section(self) -> str:
        curr_tasks = len(self.tasks)
        self.tasks = [t for t in self.tasks if not t.completed]
        return f'Cleared {curr_tasks - len(self.tasks)} tasks.'

    def view_section(self) -> list:
        result = [f'Section {self.name}:']
        for t in self.tasks:
            result.append(t.details())

        return "\n".join(result)