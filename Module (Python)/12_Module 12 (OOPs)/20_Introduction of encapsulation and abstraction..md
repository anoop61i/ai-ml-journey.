# Introduction to Encapsulation and Abstraction

## Encapsulation

Encapsulation means bundling data and the methods that work on that data inside one class, and controlling access to that data.

- The data (attributes) and behaviour (methods) live together in a class.
- Some data can be kept private, so outside code can't change it directly.
- Outside code uses public methods (getters and setters) to read or change the data safely.

### Why it matters

- Protects data from accidental or wrong changes.
- Lets you add rules, like checking that a balance never goes negative.
- You can change the inside of a class without breaking the code that uses it.

### Access levels in Python

- Public: a normal name, like `balance`. Anyone can access it.
- Protected: one underscore, like `_balance`. A hint that it is for internal use.
- Private: two underscores, like `__balance`. Python renames it, so it is hard to access from outside.

### Real-world analogy

An ATM. You can't reach into the machine and take cash. You use the buttons and screen, and the machine checks your PIN and balance first.

## Abstraction

Abstraction means hiding the complex details and showing only what is necessary.

- The user knows what an object does, not how it does it.
- In Python, it is done with abstract classes using the `abc` module.
- An abstract class can't be used to create objects directly.
- It forces child classes to write their own version of certain methods.

### Why it matters

- Keeps code simple for the person using it.
- Forces a common structure on all child classes.
- Reduces the impact of changes, since the details are hidden.

### Real-world analogy

A car. You press the accelerator and the car speeds up. You don't need to know how the engine, fuel injection and gearbox work.

## Encapsulation vs Abstraction

- Encapsulation is about protecting data by controlling access.
- Abstraction is about hiding complexity by showing only the essentials.
- Encapsulation is done with private and protected members.
- Abstraction is done with abstract classes and methods.

## Quick summary

Encapsulation keeps your data safe inside the class. Abstraction keeps your code simple by hiding the details. Together, they make code secure, clean and easy to maintain.