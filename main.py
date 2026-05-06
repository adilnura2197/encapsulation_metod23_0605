class School:
    def __init__(self, name):
        self.name = name


class Teacher(School):
    def __init__(self, name, subject):
        super().__init__(name)
        self._subject = subject

    def teach(self):
        print("Teaching...")

    def add_course(self):
        print("Course added")


t1 = Teacher("Ali", "Math")

t1.teach()
t1.add_course()
