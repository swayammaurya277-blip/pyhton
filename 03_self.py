class employee:
    language="py"
    salary=1200000

    def getinfo(self):
        print(f"the language is {self.language} . the salary is {self.salary}")

    def greet(self):
        print("goodmorning")

harshit= employee()
harshit.language="JavaScript"
harshit.greet()
harshit.getinfo()
#employee.getinfo(harshit)