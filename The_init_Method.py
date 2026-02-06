class Person:
    def __init__(self,name,age,height_in_cm):
        self.name= name
        self.age= age
        self.height_in_cm= height_in_cm
    def speak(self):
        print(f"Hello! My name is {self.name} . I am {self.age} years old.")

        Adam = Person("Adam",21,193)
        Lovelace = Person("Lovelace",22,176)
        Lucre = Person("Lucre",13,154)


        Adam.speak()
    ("Hello! My name is Adam and I am 21 years old")

        Lovelace.speak()

    (Hello! My name is lovelace and I am {22} years old.)

        Lucre.speak()
    (Hello! My name is lucre and I am {13} years old.)


