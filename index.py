# Check whether a student has passed.
marks = int(input())
if marks >= 33:
    print("Pass")
else:
    print("Fail")


# Check whether a number is divisible by both 5 and 11.
num = int(input())

if num % 5 == 0 and num % 11 == 0:
    print("Divisible")
else:
    print("Not Divisible")

# Check whether a number is a multiple of 3 or 7.
num = int(input())

if num % 3 == 0 or num % 7 == 0:
    print("Yes")
else:
    print("No")

# Check whether a year is leap year
year = int(input())

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print("Leap Year")
else:
    print("Not Leap Year")


# Find the largest among three numbers.
a = int(input())
b = int(input())
c = int(input())

if a > b and a > c:
    print("Largest:", a)
elif b > a and b > c:
    print("Largest:", b)
else:
    print("Largest:", c)

# Display grade according to marks.
marks = int(input("Enter Marks: "))
if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
elif marks >= 40:
    print("Grade D")
else:
    print("Fail")

# Check whether a character is a vowel or consonant.
ch = input("Enter Character: ")

if ch in "aeiouAEIOU":
    print("Vowel")
else:
    print("Consonant")

# Check whether a number is positive, negative, or zero.
num = int(input())

if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")

# Calculate electricity bill.
units = int(input())

if units <= 100:
    bill = units * 2
elif units <= 200:
    bill = units * 3
else:
    bill = units * 5

print("Bill =", bill)

# for loopका उपयोग तब करते हैं जब हमें किसी sequence (जैसे list, string, range) के हर element पर एक-एक करके काम करना हो।

# for loop = एक-एक करके सभी चीज़ों पर काम करो

# while loop Definition
# while loopका उपयोग तब करते हैं जब तक कोई conditionTrue है, तब तक काम बार-बार करना हो।

# Hello 5 बार प्रिंट करो

for i in range(5):
    print("Hello")

# 1 से 5 तक संख्या प्रिंट करो
for i in range(1, 6):
    print(i)

# 10 से 1 तक उल्टी गिनती प्रिंट करो
for i in range(10, 0, -1):
    print(i)

# 2 से 10 तक सभी Even Numbers प्रिंट करो
for i in range(2, 11, 2):
    print(i)

# 1 से 10 तक Odd Numbers प्रिंट करो

for i in range(1, 11, 2):
    print(i)

# 1 से 10 तक सभी संख्याओं का योग निकालो
sum = 0

for i in range(1, 11):
    sum = sum + i

print(sum)

# किसी संख्या का Table प्रिंट करो

n = 5

for i in range(1, 11):
    print(n, "x", i, "=", n * i)

# List के सभी Elements प्रिंट करो

fruits = ["Apple", "Banana", "Mango"]

for fruit in fruits:
    print(fruit)

# String के सभी Characters प्रिंट करो

name = "Python"

for ch in name:
    print(ch)

# 1 से 5 तक के Squares प्रिंट करो
for i in range(1, 6):
    print(i * i)


num = int(input("Number enter kare: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)