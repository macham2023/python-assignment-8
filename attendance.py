"""
TASK: Create an AttendanceRegister class.

Requirements:
1. The class should allow marking a student as present or absent.
2. Store attendance records in a dictionary where the student's name is the key.
3. Provide a method to check if a student was present or absent.
4. Provide a method to display the full register.

Example Usage:
    register = AttendanceRegister()
    register.mark_present("John")
    register.mark_absent("Mary")
    print(register.get_status("John"))   # "Present"
    print(register.show_register())      # {"John": "Present", "Mary": "Absent"}
"""
class AttendanceRegister:

    def __init__(self):
        self.records = {}

    def mark_present(self,student_name,is_present):
        self.records[student_name] = is_present

    def mark_attendance(self,student_name):
        return self.records.get(student_name, "record not found")

    def display_register(self):
        for key,value in self.records.items():
            if value:
                print(f"{key}:present")
            else:
                print(f"{key}:absent")

register = AttendanceRegister()
register.mark_present("Blaise",True)
register.mark_present("Macho",False)

print(register.mark_attendance("Blaise"))
register.display_register()
    
