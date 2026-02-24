# ======= Print something =======
print("Hello, world!")

# ======= Check Python version ========
import sys
print(sys.version)

# ========= Basic math=======
a = 10
b = 3
print(a + b, a - b, a * b, a / b)

# ========= Get user input ======
name = input("Enter your name: ")
print("Hello,", name)


# ======== List ======
fruits = ["apple", "banana", "cherry"]
fruits.append("orange")
fruits.insert(0, "grapes")
print(fruits)

# ========== Loop through a list ======
for f in fruits:
    print(f)

# ===== Dictionary=====
person = {"name": "Neneh", "city": "Dallas", "role": "Analyst"}
print(person["name"])


# ===== Add a new key=====
person["skills"] = ["Python", "SQL", "BI"]
print(person)
for p in person:
    print(p)


# =====If/else=====
x = 20
if x > 10:
    print("Greater than 10")
else:
    print("10 or less")
if x < 7:
    print("my first code")
else:
    print("coding is fun")

# ======For loop======
for i in range(5):
    print(i)

# ======While loop======
count = 0
while count < 3:
    print("Loop:", count)
    count += 1


def greet(name):
 return f"Hello, {name}!"

print(greet("Neneh"))

# ====== Write a file ======
with open("output.txt", "w") as f:
    f.write("This is a test.")

    #===the end======


