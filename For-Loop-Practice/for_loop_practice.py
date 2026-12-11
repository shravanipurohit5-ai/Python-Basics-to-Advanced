# 1. Print numbers from 1 to 10
for i in range(1, 11):
    print(i)

# 2. Print even numbers from 1 to 20
for i in range(1, 21):
    if i % 2 == 0:
        print(i)

# 3. Print odd numbers from 1 to 30
for i in range(1, 31):
    if i % 2 != 0:
        print(i)

# 4. Sum of numbers from 1 to 10
total = 0
for i in range(1, 11):
    total += i

print("Sum =", total)

# 5.multiplication table of 5
num = 5
for i in range(1,11):
 print(num,"x",i,"=",num*i)

# 6. Factorial of a number

 num = 5
fact = 1

for i in range(1, num + 1):
  fact *=i

print("Factorial =", fact)

# 6.Reverse a Number
num = 567
reverse = 0
while num > 0:
   digit=num % 10
   reverse = reverse * 10 + digit
   num = num // 10
print("Reverse",reverse)

# 7. palindrome 

num = 121
original= num
reverse = 0
while num > 0:
   digit=num % 10
   reverse =  reverse * 10 + digit
   num = num //10
if original == reverse:
   print("palindrome") 
else:
   print("not palindrome")   

# 7 Armstrong Number.
num= 371
original= num
total = 0
while num > 0:
   digit=num % 10
   total =  total +digit ** 3
   num = num //10
if original == total:
   print("Armstrong number") 
else:
   print("not Armstrong")   

   