class employee:
    language="py"
    salary=1200000

    def __init__(self, name, salary, language):  # dunder method which is automatically called.
        self.name =name
        self.salary =salary
        self.language =language
        print("I am creating a object")

    def getinfo(self):
        print(f"the language is {self.language} . the salary is {self.salary}")

    def greet(self):
        print("goodmorning")

harshit= employee("Harshit",1300000,"java script")
print(harshit.name,harshit.salary,harshit.language)
