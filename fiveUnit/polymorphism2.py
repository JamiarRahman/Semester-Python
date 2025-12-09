class Bird:
    def sound(self):
        print("Bird says: Chirp Chirp")

class Cat:
    def sound(self):
        print("Cat says: Meow Meow")

# একই ফাংশন, ভিন্ন ভিন্ন object পাস
def animal_sound(animal):
    animal.sound()

# object তৈরি
b = Bird()
c = Cat()

# একই ফাংশন দিয়ে দুই ধরনের object এর sound বের করলাম
animal_sound(b)  # Output: Bird says: Chirp Chirp
animal_sound(c)  # Output: Cat says: Meow Meow
