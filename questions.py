a = int(input())
if a % 2 == 0:
    print("Even number")
else :
    print("Odd number")


a = int(input())
b = int(input())
c = int(input())
if a > b and a > c :
    print("a is the greatest number")
elif b > a and b > c :
    print("b is the greatest number")
else :
    print("c is the greatest number")


n = int(input())
for i in range(2,n):
    if n % i == 0:
        print("not prime")
        break
    else:
        print("prime")



n = int(input())
a = 0 
b = 1 
for i in range(n):
    print(a)
    c = a + b 
    a = b 
    b = c
    


n = input()
reverse = ""
for digit in n:
    reverse = digit + reverse 

print(reverse)



year = int(input())
if year % 400 == 0 :
    print("Leap year")
elif year % 100 == 0 :
    print("Not leap year")
elif year % 4 == 0 :
    print("Leap year")
else:
    print("Not leap year")


n = input()
reverse = ""
for digit in n :
    reverse = digit + reverse 
if n == reverse :
    print("It is a palindrome")
else :
    print("Not a palindrome")


n = input()
total = 0 
for digit in n :
    total = total + int(digit)

print(total)


a = int(input())
b = int(input())
x = a 
y = b 
while b != 0:
    r = a % b 
    a = b 
    b = r 

gcd = a 
lcm = (x * y) // gcd 
print(gcd)
print(lcm)



a = input()
a = a.lower()
count = 0
for letter in a:
    if letter == "a" or letter == "e" or letter == "i" or letter == "o" or letter == "u" :
        count = count + 1

print(count)


n = int(input())
for i in range(1,n+1):
    print("*" * i)


a = int(input())
while a >= 1 :
    print("*" * a)
    a = a - 1


n = int(input())
for i in range(1, n+1):
    spaces = "" * (n-i)
    stars = "*" * (2*i-1)
    result = spaces + stars 
    print(result)


n = int(input())
for i in range(1, n+1):
   spaces = "" * (n-i)
   stars = "*" * (2*i-1)
   result = spaces + stars 
   print(result)

for i in range(n-1, 0, -1):
   spaces = "" * (n-i)
   stars = "*" * (2*i-1)
   result = spaces + stars 
   print(result)


n = int(input())
for i in range(1, n+1):
    for j in range(1, i+1):
        print(j, end = "")
    print()



n = int(input())
num = 1
for i in range(1, n+1):
    for j in range(1, i+1):
        print(num, end = " ")
        num = num + 1
    print()



a = input()
reverse = ""
for letter in a :
    reverse = letter + reverse 
print(reverse)



a = input()
a = a.lower()
reverse = ""
for letter in a :
    reverse = letter + reverse 

if a == reverse :
    print("Palindrome")
else :
    print("Not Palindrome")


a = input()
characters = len(a)
words = len(a.split())
sentences = a.count(".") + a.count("?") + a.count("!")
print(characters)
print(words)
print(sentences)


a = input()
a = a.lower()
b = "aeiou"
result = ""
for i in a:
    if i not in b :
        result = result + i 
print(result)


a = input()
b = {}
for ch in a :
    if ch not in b:
        b[ch] = 1 
    else:
        b[ch] = b[ch] + 1 

for ch in b :
    print(ch, b[ch])



a = input()
b = input()

if len(a) != len(b):
    print("Not Anagram")
else :
    if sorted(a) == sorted(b):
        print("Anagram")
    else :
        print("Not Anagram")


a = input()
for ch in a :
    count = 0 

    for i in a :
        if ch == i :
            count = count + 1 

    if count == 1 :
        print("First non - repeating character:", ch)
        break 
else :
    print("No non-repeating character found")



a = input()

upper = ""
for ch in a :
    if ch >= 'a' and ch <= 'z' :
        upper = upper + chr(ord(ch) - 32) 
    else :
        upper = upper + ch 
print(upper)

lower = ""
for ch in a :
    if ch >= 'A' and ch <= 'Z' :
        lower = lower + chr(ord(ch) + 32) 
    else :
        lower = lower + ch 
print(lower)


a = input()
result = ""
for i in a:
    if i not in result:
        result = result + i 

print(result)


a = input()
words = a.split()
longest = ""
for i in words:
    if len(i) > len(longest):
        longest = i 

print(longest)



array = list(map(int,input().split()))
mx = array[0]
mn = array[0]
for x in array:
    if x > mx :
        mx = x 
    if x < mn :
        mn = x

print("Maximum:", mx)
print("Minimum:", mn)


array = list(map(int,input().split()))
reverse = []
for x in array :
    reverse = [x] + reverse 

print(reverse)


array = list(map(int,input().split()))
array.sort()
largest = array[-1]
second = array[-2]
print(largest)
print(second)



array = list(map(int,input().split()))
for i in range(len(array)):
    for j in range(len(array)-1):
        if array[j] > array[j + 1]:
            array[j] , array[j + 1] = array[j + 1] , array[j]

print("sorted array:", array)



array = list(map(int,input().split()))
for i in range(len(array)):
    for j in range(i + 1, len(array)):
        if array[i] > array[j]:
            array[i], array[j] = array[j], array[i]
print("sorted array:", array)



array = list(map(int,input().split()))
for i in range(1, len(array)):
    j = i
    while j > 0 and array[j] < array[j - 1]:
        array[j], array[j - 1] = array[j - 1], array[j]
        j = j - 1 
print("sorted array:", array)



arr = list(map(int,input().split()))
pivot = arr[0]
left = []
right = []
for x in arr[1:]:
    if x < pivot:
        left.append(x)
    else:
        right.append(x)
left.sort()
right.sort()
result = left + [pivot] + right 
print("sorted array:", result)


arr = list(map(int,input().split()))
mid = len(arr)//2
left = arr[:mid]
right = arr[mid:]
left.sort()
right.sort()
result = []
while left and right:
    if left[0] < right[0]:
        result.append(left.pop())
    else:
        result.append(right.pop(0))
result = result + left + right 
print("sorted array:", result)




array = list(map(int, input().split()))
checked = []
result = []

for x in array:
    if x not in checked:
        count = 0
        for i in array:
            if x == i:
                count = count + 1

        pair = [x, count]
        result.append(pair)
        checked.append(x)

print(result)


array = list(map(int,input().split()))
result = []
for x in array:
    if x not in result:
        result.append(x)
print(result)


array = list(map(int,input().split()))
search = int(input())
length = len(array)
for i in range(length):
    if array[i] == search:
        print("Found",i)
        break
else:
    print("Not Found")



array = list(map(int,input().split()))
search = int(input())
a = 0
b = len(array)
c = b - 1

while a <= c:
    d = (a + c) // 2
    if array[d] == search :
        print("Found",d)
        break
    elif array[d] < search:
        a = d + 1 
    else:
        c = d - 1
else:
    print("Not found")


def linear_search(array, search):
    for i in range(len(array)):
        if array[i] == search:
            print("Found at", i)
            break
    else:
        print("Not Found")

array = list(map(int, input().split()))
search = int(input())
linear_search(array, search)


def binary_search(array, search):
    a = 0
    b = len(array)
    c = b - 1
    while a <= c:
        d = (a + c) // 2
        if array[d] == search:
            print("Found at", d)
            break
        elif array[d] < search:
            a = d + 1
        else:
            c = d - 1
    else:
        print("Not Found")

array = list(map(int, input().split()))
search = int(input())
binary_search(array, search)


class Student:
    def _init_(self,name,age):
        self.name = name 
        self.age = age 
s1 = Student("Ravi",18)
s2 = Student("Priya",19)

print(s1.name,s1.age)
print(s2.name,s2.age)



class Employee:
    def _init_(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name 
        self.salary = salary 

    def display(self):
        print("ID:", self.emp_id)
        print("Name:", self.name)
        print("Salary:", self.salary)

e1 = Employee(101, "Rahul", 25000)
e2 = Employee(102, "Priya", 30000)

e1.display()
e2.display()


class BankAccount:
    def __init__(self):
        self.__balance = 1000

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, amount):
        if amount >= 0:
            self.__balance = amount
        else:
            print("Invalid balance")

acc = BankAccount()

print(acc.balance)

acc.balance = 5000
print(acc.balance)

acc.balance = -100
print(acc.balance)