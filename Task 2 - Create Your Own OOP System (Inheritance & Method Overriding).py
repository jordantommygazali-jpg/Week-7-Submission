class parent:
    def __init__(self, name, breed, age, toy):
        self.name = name
        self.breed = breed
        self.age = age
        self.toy = toy

        def name(self, name):
            print(f"{self.name} name is {name}")

        def breed(self, breed):
            print(f"{self.name} breed is {breed}")

        def age(self, age):
            print(f"{self.name} age is {age}")
        
        def toy(self, toy):
            print(f"{self.name} is eating {toy}")

class child1:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed
        super().__init__(name)

        def name(self, name):
            print(f"{self.name} name is {name}")

        def breed(self, breed):
            print(f"{self.name} breed is {breed}")

class child2:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        super().__init__(name)

        def name(self, name):
            print(f"{self.name} name is {name}")
        
        def age(self, age):
            print(f"{self.name} age is {age}")

class child3:
    def __init__(self, name, toy):
        self.name = name
        self.toy = toy
        super().__init__(name)

        def name(self, name):
            print(f"{self.name} name is {name}")
        
        def toy(self, toy):
            print(f"{self.name} toy is {toy}")



marlo = parent("Marlo", "Golden Retriever", 3, "bone")
print(f"{marlo.name} breed is {marlo.breed} and age is {marlo.age} and toy is {marlo.toy}")

marlo1 = child1("Marlo1", "Golden Retriever")
print(f"{marlo.name} breed is {marlo.breed}")

marlo2 = child2("Marlo2", 3)
print(f"{marlo.name} age is {marlo.age}")

marlo3 = child3("Marlo3", "bone")
print(f"{marlo.name} toy is {marlo.toy}")