# ASSESSMENT 1



#1. Enter two numbers and find their sum

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
sum = a + b
print("Sum =", sum)


#2. Enter two numbers and perform all arithmetic operations

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
print("Sum =", a + b)
print("Difference =", a - b)
print("Product =", a * b)
print("Quotient =", a / b if b != 0 else "Division by zero error")
print("Modulus =", a % b if b != 0 else "Modulus by zero error")


#3. Enter length and breadth of a rectangle and find its area

length = float(input("Enter length of rectangle: "))
breadth = float(input("Enter breadth of rectangle: "))
area = length * breadth
print("Area of rectangle =", area)


#4. Enter base and height of a triangle and find its area

base = float(input("Enter base of triangle: "))
height = float(input("Enter height of triangle: "))
area = 0.5 * base * height
print("Area of triangle =", area)


#5. Calculate square of a given number

num = float(input("Enter a number: "))
square = num ** 2
print("Square =", square)


#6. Calculate cube of a given number

num = float(input("Enter a number: "))
cube = num ** 3
print("Cube =", cube)


#7. Enter marks of five subjects and calculate total and percentage

marks = []
for i in range(1, 6):
    mark = float(input(f"Enter marks for subject {i}: "))
    marks.append(mark)

total = sum(marks)
percentage = total / 5
print("Total Marks =", total)
print("Percentage =", percentage, "%")


#8. Enter P, T, R and calculate Simple Interest

P = float(input("Enter Principal (P): "))
T = float(input("Enter Time (T in years): "))
R = float(input("Enter Rate of Interest (R): "))

SI = (P * T * R) / 100
print("Simple Interest =", SI)


#9. Enter length and breadth of a rectangle and find its perimeter

length = float(input("Enter length of rectangle: "))
breadth = float(input("Enter breadth of rectangle: "))

perimeter = 2 * (length + breadth)
print("Perimeter of rectangle =", perimeter)




# ASSESMENT 2


# 1. Check if number is divisible by 5 & Calculate Road Tax



# Check divisibility by 5
number = int(input("Enter a number to check if it's divisible by 5: "))
if number % 5 == 0:
    print("The number is divisible by 5.")
else:
    print("The number is NOT divisible by 5.")

# Calculate road tax based on bike price
price = float(input("Enter the bike price: "))

if price > 80000:
    tax = price * 0.15
elif price > 40000:
    tax = price * 0.10
else:
    tax = price * 0.05

total_price = price + tax
print(f"Road tax: Rs. {tax}")
print(f"Total price including tax: Rs. {total_price}")


#2. Day of the week from number (1-7)

day_number = int(input("Enter a number (1-7) for the day of the week: "))
days = {
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
    7: "Sunday"
}

day = days.get(day_number, "Invalid input! Enter a number between 1 and 7.")
print("Day:", day)


# 3. Electricity bill calculation

units = float(input("Enter electricity units consumed: "))
bill = 0

if units <= 50:
    bill = units * 0.50
elif units <= 150:
    bill = (50 * 0.50) + (units - 50) * 0.75
elif units <= 250:
    bill = (50 * 0.50) + (100 * 0.75) + (units - 150) * 1.20
else:
    bill = (50 * 0.50) + (100 * 0.75) + (100 * 1.20) + (units - 250) * 1.50

surcharge = bill * 0.20
total_bill = bill + surcharge

print(f"Electricity Bill: Rs. {total_bill:.2f} (including 20% surcharge)")



# 4. Menu-based calculator



num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("\nSelect Operation:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
print("5. Floor Division")
print("6. Exponentiation")

choice = int(input("Enter choice (1-6): "))

if choice == 1:
    result = num1 + num2
    print("Result:", result)
elif choice == 2:
    result = num1 - num2
    print("Result:", result)
elif choice == 3:
    result = num1 * num2
    print("Result:", result)
elif choice == 4:
    if num2 != 0:
        result = num1 / num2
        print("Result:", result)
    else:
        print("Division by zero error!")
elif choice == 5:
    if num2 != 0:
        result = num1 // num2
        print("Result:", result)
    else:
        print("Division by zero error!")
elif choice == 6:
    result = num1 ** num2
    print("Result:", result)
else:
    print("Invalid choice!")

#ASSESSMENT 3 

#1. Print even numbers from 121 to 229 using for loop

for num in range(121, 230):
    if num % 2 == 0:
        print(num, end=" ")


#2. Print odd numbers from 521 to 229 using while loop

num = 521
while num >= 229:
    if num % 2 != 0:
        print(num, end=" ")
    num -= 1



#3. Print all alphabets from a to z using for loop

for ch in range(ord('a'), ord('z') + 1):
    print(chr(ch), end=" ")
    
    

#4. Sum of all even numbers between 1 to n

n = int(input("Enter n: "))
total = 0
for num in range(1, n+1):
    if num % 2 == 0:
        total += num
print("Sum of even numbers =", total)



#5. Sum of all odd numbers between 1 to n

n = int(input("Enter n: "))
total = 0
for num in range(1, n+1):
    if num % 2 != 0:
        total += num
print("Sum of odd numbers =", total)



#6. Count number of digits in any number

num = int(input("Enter a number: "))
count = 0
while num != 0:
    num //= 10
    count += 1
print("Number of digits =", count)



#7. Print table of given number

n = int(input("Enter a number: "))
for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")



#8. Print squares from 1 to 20

for num in range(1, 21):
    print(f"{num}² = {num ** 2}")



