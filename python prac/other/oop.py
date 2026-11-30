# class Car:
#     def __init__(self, model,year,color,for_sale):
#         self.model = model
#         self.year = year
#         self.color = color
#         self.for_sale = for_sale

#     def drive(self):
#         print(f'you drive the {self.model}')
    
#     def stop(self):
#         print(f"You stop the {self.model}")

# car1 = Car('Landrover', 2013, 'white', False)

# # print(car1.model)
# # print(car1.year)
# # print(car1.color)
# # print(car1.for_sale)

# # print(car2.model)
# # print(car2.year)
# # print(car2.color)
# # print(car2.for_sale)

# car1.stop()




# class variables

# class Student:

#     class_year = 2024
#     num_students = 0

#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#         Student.num_students += 1

# student1 = Student("spongebob", 30)

# student2 = Student("patrick", 35)

# student3 = Student("Squidword", 34)


# print(student3.name)
# print(student3.age)
# print(Student.class_year)
# print(Student.num_students)

# print(f'My graduating class of {Student.class_year} had {Student.num_students} students')




#Inheratince


# class Animals:
#     def __init__(self, name):
#         self.name = name
#         self.is_alive = True

#     def sleep(self):
#         print(f"{self.name} is sleeping")

#     def eating(self):
#         print(f"{self.name} is eating")

# class Dog(Animals):
#     def sound(self):
#         print('Woof')
    

# class Cat(Animals):
#     def sound(self):
#         print('Meow')

# class Mouse(Animals):
#     def sound(self):
#         print('Sqeek')

# dog = Dog('scooby')
# mouse = Mouse('Micky')
# cat = Cat("Garfield")

# mouse.sleep()
# mouse.eating()
# mouse.sound()

# dog.sleep()
# dog.eating()
# dog.sound()

# cat.sleep()
# cat.eating()
# cat.sound()

# class Animal:
#     def __init__(self, name):
#         self.name = name

#     def sleep(self):
#         print(f"{self.name} is sleeping")

#     def eat(self):
#         print(f"{self.name} is eating")

# class Preditor(Animal):
#     def hunt(self):
#         print(f"{self.name} is hunting")

# class Prey(Animal):
#     def flee(self):
#         print(f"{self.name} is fleeing")

# class Fish(Preditor,Prey):
#     pass

# class Rabit(Prey):
#     pass

# class Hawk(Preditor):
#     pass

# hawk=Hawk('Rambo')
# fish = Fish('Nemo')
# rabit = Rabit('Easter')

# hawk.sleep()
# hawk.eat()
# hawk.hunt()

# rabit.sleep()
# rabit.eat()
# rabit.flee()

# fish.sleep()
# fish.eat()
# fish.flee()
# fish.hunt()