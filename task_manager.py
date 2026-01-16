import json
import os
from datetime import datetime

class Task:
    def __init__(self, title, description="", priority=3):
        self.id = datetime.now().timestamp()
        self.title = title
        self.description = description
        self.priority = priority
        self.completed = False
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M")
    
    def mark_complete(self):
        self.completed = True
        self.completed_at = datetime.now().strftime("%Y-%m-%d %H:%M")
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'priority': self.priority,
            'completed': self.completed,
            'created_at': self.created_at
        }

class TaskManager:
    def __init__(self, filepath="tasks.json"):
        self.filepath = filepath
        self.tasks = []
        self.load_tasks()
    
    def add_task(self, title, description="", priority=3):
        task = Task(title, description, priority)
        self.tasks.append(task)
        self.save_tasks()
        print(f"✓ Added: {title}")
        return task
    
    def list_tasks(self):
        if not self.tasks:
            print("No tasks found.")
            return
        
        print("\n" + "="*50)
        print("YOUR TASKS".center(50))
        print("="*50)
        
        for i, task in enumerate(self.tasks, 1):
            status = "✓" if task.completed else "○"
            priority_map = {1: "HIGH", 2: "MED", 3: "LOW"}
            print(f"{i}. [{status}] {task.title}")
            print(f"   Priority: {priority_map[task.priority]}")
            if task.description:
                print(f"   Note: {task.description}")
            print()
    
    def complete_task(self, task_number):
        if 1 <= task_number <= len(self.tasks):
            task = self.tasks[task_number-1]
            task.mark_complete()
            self.save_tasks()
            print(f"✓ Completed: {task.title}")
            return True
        print("Invalid task number.")
        return False
    
    def save_tasks(self):
        with open(self.filepath, 'w') as f:
            json.dump([task.to_dict() for task in self.tasks], f, indent=2)
    
    def load_tasks(self):
        if os.path.exists(self.filepath):
            try:
                with open(self.filepath, 'r') as f:
                    data = json.load(f)
                    self.tasks = [Task(item['title'], item['description'], item['priority']) for item in data]
            except:
                self.tasks = []

def main():
    manager = TaskManager()
    
    if not manager.tasks:
        manager.add_task("Learn Python basics", "Complete online course", 1)
        manager.add_task("Build GitHub portfolio", "Add 3+ projects", 1)
        manager.add_task("Practice Git commands", "Daily commits", 2)
    
    while True:
        print("\n" + "="*50)
        print("TASK MANAGER v1.0".center(50))
        print("="*50)
        print("1. View All Tasks")
        print("2. Add New Task")
        print("3. Mark Task Complete")
        print("4. Exit")
        print("="*50)
        
        choice = input("\nSelect option (1-4): ").strip()
        
        if choice == "1":
            manager.list_tasks()
        
        elif choice == "2":
            title = input("Task title: ").strip()
            if title:
                desc = input("Description (optional): ").strip()
                print("Priority: 1=High, 2=Medium, 3=Low")
                try:
                    priority = int(input("Priority (1-3): "))
                    if priority not in [1,2,3]:
                        priority = 3
                except:
                    priority = 3
                manager.add_task(title, desc, priority)
        
        elif choice == "3":
            manager.list_tasks()
            if manager.tasks:
                try:
                    task_num = int(input("Task number to complete: "))
                    manager.complete_task(task_num)
                except:
                    print("Please enter a valid number.")
        
        elif choice == "4":
            print("\nTasks saved. Goodbye!")
            break
        
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
