import json
import os
from datetime import datetime
class Student:
    def __init__(self, sid, name, age):
        self.id = sid
        self.name = name
        self.age = age
    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "age": self.age
        }
class StudentManager:
    def __init__(self):
        self.file = "students.json"
        self.report = "report.txt"
        self.added = 0
        self.updated = 0
        self.deleted = 0
        if not os.path.exists(self.file):
            with open(self.file, "w") as f:
                json.dump([], f)
    def load(self):
        with open(self.file, "r") as f:
            return json.load(f)

    def save(self, data):
        with open(self.file, "w") as f:
            json.dump(data, f, indent=4)

    def add_student(self):
        data = self.load()

        sid = input("ID: ")

        for s in data:
            if s["id"] == sid:
                print("ID already exists!")
                return

        name = input("Name: ")
        age = input("Age: ")

        student = Student(sid, name, age)
        data.append(student.to_dict())
        self.save(data)

        self.added += 1
        print("Student Added!")

    def view_students(self):
        data = self.load()

        if not data:
            print("No Records")
            return

        for s in data:
            print(s)

    def search_student(self):
        sid = input("Enter ID: ")
        data = self.load()

        for s in data:
            if s["id"] == sid:
                print(s)
                return

        print("Student Not Found")

    def update_student(self):
        sid = input("Enter ID: ")
        data = self.load()

        for s in data:
            if s["id"] == sid:
                s["name"] = input("New Name: ")
                s["age"] = input("New Age: ")

                self.save(data)
                self.updated += 1

                print("Updated!")
                return
        print("Student Not Found")
    def delete_student(self):
        sid = input("Enter ID: ")
        data = self.load()

        for s in data:
            if s["id"] == sid:
                data.remove(s)

                self.save(data)
                self.deleted += 1

                print("Deleted!")
                return

        print("Student Not Found")

    def generate_report(self):
        total = len(self.load())

        with open(self.report, "w") as f:
            f.write("STUDENT REPORT\n")
            f.write("====================\n")
            f.write(f"Total Records: {total}\n")
            f.write(f"Added: {self.added}\n")
            f.write(f"Updated: {self.updated}\n")
            f.write(f"Deleted: {self.deleted}\n")
            f.write(f"Timestamp: {datetime.now()}\n")

        print("Report Saved!")