
# def gopal():       # parameters ()
#     print("this is gopal funcetion")
# gopal()            # arguments()

# import builtins
# print(dir(builtins))

# def fun1(name):
#     print("Name", name)
# fun1("Gopal")
# fun1("Ram")  
# fun1("Hanuma")

# def fun2(name,age,course): # parameters
#     print("Name:", name)
#     print("age:", age)
#     print("course:", course)
# fun2("Rama",18,"python")   # These are arguments
# fun2("Hanuma",20,"Linux")

# def fun3(a,b):
#     print(a+b)
# fun3(10,20)
# fun3(20,30)
# def fun4(a,b):
#     print(a*b)
# a = int(input("enter a value:"))
# b = int(input("enter b value:"))
# fun4(int(input("enter a value:")), int(input("enter b value:")))   
# def fun5(a,b,c):
#     print(a+b+c)
# fun5(int(input("enter a value:")), int(input("enter b value:")), int(input("enter c value:")))    
# def cal(a,b):
#     addition = a+b
#     subtraction = a-b
#     multiplication = a * b
#     division = a/b
#     floor_division = a//b
#     power = a**b
#     remainder = a % b
    # return addition,subtraction,multiplication,division,floor_division,power,remainder
# output = cal(int(input("enter a value:")),int(input("enter b value:")))
# print(output)

# add, sub, mul, div, f_div, pwr, rem = cal(int(input("enter a value: ")), int(input("enter b value: ")))
# print("Addition:", add)
# print("Subtraction:", sub)
# print("multiplication:",mul)
# print("division:",div)
# print("floor_division:",f_div)
# print("power:",pwr)
# print("remainder:",rem)

# def default1(name="gopal"):
#     print("welcome", name)
# default1("Rama")
# first parameter non-default and next parameter default 
# def student(name, age = 18):
#     print(name, age)
# student("ram")

#Keyword arguments
#Arguments can be passed using parameter names.

# def student(name, age, course):
#     print(name, age , course)

# student(name="ram", age=20, course="python")

# Keyword arguments
# Arguments can be passed using parameter names.

# def fun11(name,age,course):
#     print(name,age,course)
# fun11(name="Hanuma", age=25,course="Linux")

#*args collects positional arguments into a tuple

# def fun12(*numbers):
#     print(numbers)
#     print(sum(numbers))

# fun12(10,20)
# fun12(10,20,30,40)
# fun12(10,20,30,40,50)

# def fun13(*name):
#     for names in name:
#         print(names)
# fun13("rama1","rama2")

# keyword-based variable (**)
#Key: Value
# def student_details(**details):
#     print(details)

# student_details(
#     name="rama",
#     age=18,
#     course="Python",
#     city="Bangalore",
#     state="AP"
# )

# Scope of variables – Local and Global

# Local variable within function 

# Global variable outside function 

# gname = "kgr1" #(outside any function is global variable

# def fun21():
#     global gname     # global variable 
#     gname = "kgr2"
#     print(gname)

# fun21()
# def fun22():
#     global gname
#     gname = "kgr3"
#     print(gname)
# fun22()

# def fun23():
#     global gname
#     gname = "kgr4"
#     print(gname)
# fun23()


# def message():
#     print("Welcome to Python")

# message()    




    

    


    