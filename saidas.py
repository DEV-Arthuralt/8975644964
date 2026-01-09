from datetime import datetime

class Task:
    def _init_(self, title, description, due_date, priority):
        self.title = title
        self.description = description
        self.due_date = due_date  # string YYYY-MM-DD
        self.priority = priority  # 1 = baixa | 2 = média | 3 = alta
        self.completed = False
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def mark_completed(self):
        self.completed = True

    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "priority": self.priority,
            "completed": self.completed,
            "created_at": self.created_at
        }

    @staticmethod
    def from_dict(data):
        task = Task(
            data["title"],
            data["description"],
            data["due_date"],
            data["priority"]
        )
        task.completed = data["completed"]
        task.created_at = data["created_at"]
        return task