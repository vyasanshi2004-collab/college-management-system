class Person:
    def __init__(self, u_id , name ,age ,  gender, mobile):
        self.u_id = u_id
        self.name = name
        self.age = age 
        self.gender = gender
        self.mobile = mobile

    def login(self):
        pass

    def logout(self):
        pass

    def display(self):
        return f" {self.u_id} , {self.age}, {self.gender} , {self.mobile}"
        
        # from prettytable import PrettyTable
        # from database import person

        # table = PrettyTable()

        # table.field_names = [
        # "id" , "name" ,"age" ,  "gender", "mobile"
        # ]

        # for p in person:
        #     table.add_row([
            
        #     p["id"],
        #     p["name"],
        #     p["age"],
        #     p["gender"],
            
        #     p["mobile"]
        #     ])

        # print(table)

# details = input("enter details")
# id , name , age , gender , contact = [x.strip() for x in details.split(',')]
# p = Person(id, name , age, gender , contact)
# # p1 = Person(1 , "shreya" , 22 , "Female", "87654433" )

# print(p.name)     
# print(p.display())     
        



