def fun1():
    print("Hello this is function1")
fun1()

def fun2(name):
    print(f"Hello {name},this is function2")
fun2("Sam")

def fun3():
    return "Hi I am from function3....Jackson"
print(fun3())

def fun4(a,b):
    return a+b
result=fun4(10,20)
print("Result of function4 is:",result)

def fun5(name="Johnny"):
    print(f"Hello {name},this is function5")
fun5()
fun5("Jimmy")

def fun6(a,b):
    return a+b,a-b,a*b
print(fun6(10,10))