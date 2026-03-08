class student:
    name=  'Aarya'
    age = 12
    print("Hi I am a student \n My name is : ", name)
    print("My age is : ", age)

obj = student()    

class Vehicle:
        # create init method
    def __init__(self, max_speed, mileage):
        self.max_speed = max_speed
        self.mileage = mileage
        print("Max Speed: ", self.max_speed)
        print("Mileage: ", self.mileage)    

obj =  Vehicle(240, 18)
        

class Parrot:
    # class attribute
    species = "bird"

    # instance attribute
    def __init__(self, name, age):
        self.name = name
        self.age = age

obj1 = Parrot("chiku", 2)      
print("The name of the Parrot1 {} anad its a cute name.It ia {} years old".format(obj1.name,obj1.age))  

obj2 = Parrot("Blu", 1)
print("The name of the Parrot2 {} and its a cute name.It is {} years old".format(obj2.name,obj2.age))