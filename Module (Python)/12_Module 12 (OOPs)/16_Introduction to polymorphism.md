# Polymorphism Explained

## What is it?

Polymorphism comes from Greek: poly means many, morph means forms. In programming, it means one interface, many forms. You call the same method name on different objects, and each object responds in its own way.

## Why it matters

- Less repeated code, because you write one piece of logic that works with many types.
- Easy to extend, because you can add a new type without changing the old code.
- Cleaner design, because callers don't need to know the exact type they are dealing with.

## Two main kinds

1. **Runtime polymorphism (method overriding):** A child class replaces a method of its parent class. Python decides which version to run while the program is running.
2. **Compile-time polymorphism (method overloading):** Same method name with different parameters. Java and C++ support this directly. Python does it with default or variable arguments.

## Example in Python

```python
class Animal:
    def speak(self):
        return "Some sound"

class Dog(Animal):
    def speak(self):
        return "Woof!"

class Cat(Animal):
    def speak(self):
        return "Meow!"

class Cow(Animal):
    def speak(self):
        return "Moo!"

def make_it_speak(animal):
    print(animal.speak())

for pet in [Dog(), Cat(), Cow()]:
    make_it_speak(pet)
```

### Output

```
Woof!
Meow!
Moo!
```

## How the example works

- Animal defines a speak method.
- Dog, Cat and Cow each override speak with their own behaviour.
- The function make_it_speak doesn't care which animal it gets. It just calls speak.
- Python picks the right version at runtime. That is polymorphism.

## Duck typing

Python also has duck typing: if it walks like a duck and quacks like a duck, it is a duck. The objects don't even need a shared parent class. They only need a method with the same name.

```python
class Robot:
    def speak(self):
        return "Beep boop"

make_it_speak(Robot())  # Beep boop
```

## Real-world analogy

Think of the pause button. On a music player it pauses a song. On a video player it pauses a video. On a game it pauses the game. Same button, different behaviour depending on the thing.

## Quick summary

Polymorphism means one name, many behaviours. Write code against what an object can do, not what it is, and your code becomes flexible and easy to grow.