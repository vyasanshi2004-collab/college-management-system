from personclass import Person
import json
class Admin(Person):
    def __init__(self, u_id, name, age, gender, mobile):
        super().__init__(u_id, name, age, gender, mobile)  # initialize Person attributes
    
    def add_person(self):
        
        details = input("Enter details (id, name, age, gender, contact): ")
        id_str, name, age_str, gender, contact = [x.strip() for x in details.split(',')]

        # Convert numeric fields
        u_id = int(id_str)
        age = int(age_str)

        p = Person(u_id, name, age, gender, contact)
        print(p.name)
        print(p.display())
    def serialize(self):
        return f"{self.u_id},{self.name},{self.age} , {self.gender} , {self.mobile}"

        with open("students.txt" , "w") as f:
            for item in details:
                f.write(f"{item}")


    def delete_person(self):
        d_id = int(input("Enter the user id you want to delete"))
       

    
        



    
a = Admin(1 , "anshika" , 22, "female", "87877676")
# a.add_person()   
print(a.name)
print(a.serialize())