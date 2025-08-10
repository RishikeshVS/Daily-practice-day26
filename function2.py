# Returns the sum of all numbers provided as arguments
def addall(*nums):
    total=sum(nums)
    print(f"Adding {nums} gives {total}")
addall(1,2,3,4,5)

# A function calling itself is a recursive function
def fact(n):
    if n==0:
        return 1
    return n*fact(n-1)
print(f"Factorial of 5 is:{fact(5)}")


