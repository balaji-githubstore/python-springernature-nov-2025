class Student:
    school_name=None
    school_address=None

    def __init__(self):
        self.id=None
        self.name=None
        self.email_id=None
        self.percentage=None

    def print_student_detail(self):
        print("Student Id:",self.id)
        print("Student Name:", self.name)


