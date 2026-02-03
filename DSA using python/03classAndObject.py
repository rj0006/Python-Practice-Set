# Classes Objects in python

l1 = [10, 20, 30]
l1.append(40)
#l1.show()
'''AttributeError: 'list' object has no attribute 'show'
this error is says this function called 'attribute'
Example -- '''
class code:
    x = 5
    print("hlo")
    def new():
        print('Hello World')
    # 'x' and 'new' are attributes
    
    
    
# Objects
#   Object is an instance of a class - Objects are of two types
#   - Class object  - Instance object
class Test:
    x = 5
    def f1():
        print('Hello')
    def f2():
        print('World')
t1=Test()
t2=Test()   # t1 and t2 are two object that represent and create 'instance object'
t3=Test     # t3 is an object that represent 'class object'
print(t2)

# Example - 01
class Test1:
    def __init__(self):
        self.a = 4
        self.b = 6
tt1 = Test1()
print('Example 1 -\n', tt1.a, tt1.b)
print(tt1.a, tt1.b)

# Example - 02
class Test2:
    def __init__(self, a, b):
        self.a = a
        self.b = b
tt1 = Test2(5, 6)
tt2 = Test2(7, 8)
print('Example 2 -\n',tt1.a, tt1.b)
print(tt2.a, tt2.b)

# Example - 03
    # In python in working with method, may encounter different type of method like - 
    # Instance, class, or static method
    
class Test3:
    def instace_method(self, arg1, arg2):
        print('1. Instance - define using the `def` keyword and take `self` as the first parameter',f"Instance method : {arg1}, {arg2}")
        
    @classmethod
    def class_method(cls, arg1, arg2):
        print('2. class method define using `@classmethod` decorator and take `cls` as the first parameter', f"Class method : {arg1}, {arg2}")
    
    @staticmethod
    def static_method(arg1, arg2):
        print("3. These method don't modify or access class or instance state, define using `@staticmethod` decorator.", f"Static method : {arg1}, {arg2}")
    
# Creating an instance of the class
obj = Test3()

# Call instance method
obj.instace_method(1, 2)

# Calling class method
Test3.class_method(3, 4)

# Calling static method
Test3.static_method(5, 6)

