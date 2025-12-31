class Animal:
    def __init__(self, name, age, sound):
        self.name = name
        self.age = age
        self.sound = sound

    def make_sound(self):
        print(f"{self.name} makes a sound: {self.sound}")

class Dog(Animal):
    def __init__(self, name, age, sound, breed):
        super().__init__(name, age, sound)
        self.breed = breed
    
    def display_info(self):
        print(f"Dog Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Breed: {self.breed}")
        print(f"Sound: {self.sound}")

dog_instance = Dog(name="Buddy", age=3, sound="bark", breed="Labrador")

print(f"Data type of dog_instance: {type(dog_instance)}")

dog_instance.make_sound()
dog_instance.display_info()