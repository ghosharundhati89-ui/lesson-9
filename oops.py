class student:
    Grade=10
    name="penguin" 
    def introduction(self):
        print("Hi i am a student")
    def details(self):  
        print("my name is",self.name)
        print("I study in grade",self.Grade)  
ob=student()
ob.introduction()
ob.details()
        