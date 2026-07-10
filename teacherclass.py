from personclass import Person
class Teacher(Person):
    def __init__(self, id , name ,age ,  gender, mobile , employee_id , subject, salary):
        super().__init__(id , name ,age ,  gender, mobile)
        self.employee_id = employee_id
        self.subject = subject
        self.__salary = salary 
        
    


t1 = Teacher(1 , "shreya" , 22 , "Female", "87654433" ,"EMP001" , "Python" , 50000 )
print(t1.name)