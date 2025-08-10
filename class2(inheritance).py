class IamParent:
    def method(self):
        print("I am Parent method")
    def another_method(self):
        print("I am another method in Parent class")
        
class IamChild(IamParent):
    def method(self):
        print("I am Child method")

obj=IamChild()
obj.method()
obj.another_method()  # This will call the method from the parent class
