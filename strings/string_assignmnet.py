#task1
print('quetta')
print("quetta")
print("it's a sunny day in lahore")
print('our teacher said "welldone"')
#task2
city="bahawalpur"
print(city)
address='''house 12,street 5
model town
bahawalpur'''
#task3
word="Pakistan"
print(word[0])
print(word[3])
print(word[-1])

# Task 4

city = "Multan"

for letter in city:
    print(letter)

#task5
word1="Islamabad"
word2="Minar e Pakistan"
print(len(word1))
print (len(word2))

# task6 
sentence="python is easy and fun"
print("easy" in sentence)
print("hard" not in sentence)

#taks7
city="faisalabad"
# index of every letter f=0,a=1,i=2,s=3,a=4,l=5,a=6,b=7,a=8,d=9
print(city[0:6])
print(city[0:3])
print(city[6:10])
print(city[6:9])
print(city[9:10])


#task8
phone="03001234567"
print(phone[0:4])
print(phone[4:11])
print(phone[-7:])
# task9
s="welcome to python class"
print(s.strip())
print(s.upper())
c="PYTHON IS FUN"
print(c.lower())
#task10
line ="i live in lahore"
print(line.replace("lahore","karachi"))
print(line)

# task11
names="ali, sara,hamza"
city="lahore-multan-quetta"
names= names.split(",")
print(names)
city=city.split("-")
print(city)

#task12
first="ayesha"
last="khan"
print((first+last))
print((first+" "+last))
print("welcome,Ayesha Khan!")

#task13
age=20
# print("Ayesha is " + age) #can only concatenate str (not "int") to str
print (f"ayesha is {age} years old.")

#task 14
price=250.00
qty =5
print("Price: 250.00")
print("Total for 3 items:750 PKR")


#task15

print("She said \"Pakistan Zindabad\"")
print('It\'s a holiday today')
print("C:\\Users\\Ali")
print("Lahore\nKarachi")
print("Name\tSara")

# task16

print("minar e pakistan".title())
print("quetta".capitalize())
print("ISLAMABAD".lower().capitalize()) 

# task17
text = "banana bread"
print(text.count("a"))
print(text.find("bread"))
print(text.find("cake"))

#TASK18

print("Bahawalpur".startswith("Baha"))
print("Bahawalpur".endswith("pur"))
print("2026".isdigit())
print("20 26".isdigit())
print("Lahore".isalpha())
print("Lahore2026".isalpha())

# TASK19

cities = ["Lahore", "Multan", "Quetta"]
print("-".join(cities))
words = ["Pakistan", "Zindabad"]
print(" ".join(words))

# TASK20
email = " Hamza.Ali@Gmail.com "
clean = email.strip().lower()
print(clean)
print("@" in clean)
print(clean.endswith(".com"))
at = clean.find("@")
print(at)
username = clean[:at]
print(f"Username: {username}")



