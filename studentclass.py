from personclass import Person
from stud_activities import Sports , Cultural
class Student(Person , Sports , Cultural):
      def __init__(self, id , name ,age ,  gender, mobile, rollNo , course ,semester ,  marks, attendence):
        super().__init__(id , name ,age ,  gender, mobile)
        self.rollNo = rollNo
        self.course = course
        self.semester = semester 
        self.__marks = marks
        self.attendence = attendence

      def view_result(self):
          pass
      
      def calculate_percentage(self):
          pass
      
      def pay_fee(self):
          pass
      
      def display(self):
          super().display()
          pass
      
      def search(self ,*args):
          pass
  

      FILE = "students.txt"

      def serialize(self):
            return f"{self.id},{self.name},{self.marks}"
          
        #   from prettytable import PrettyTable
        #   from database import person

        #   table = PrettyTable()

        #   table.field_names = [
        #     "rollNo" , "course" ,"semester" ,  "marks", "attendence"
        #     ]
          

        #   for p in person:
                
        #          super().display() + table.add_row([
                    
                    
        #             p["rollNo"],
        #             p["course"],
        #             p["age"],
        #             p["semester"],
                    
        #             p["marks"],
        #             p["attendence"]
        #             ])

        #   print(table)

        


s1 = Student(1,"anshi", 21,"female", "874765", "EN22cs301154","AI",8 ,99 , 75 )
print(s1.age)
print(s1.display())
print(Student.FILE)
print(s.serialize())
# print(s1.search("rahull"))