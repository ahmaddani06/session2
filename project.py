print(5 == 5) # True
print(5 == 6) # False
print("hellp" == "hello") # True

print(5 != 6) # True
print("apple" != "apple") # False

print(10 > 5) # True
print(3 < 8) # True
print(7 >= 7) # True
print(4 <= 2) # False

my_age = 20
driving_age = 19

print(my_age >= driving_age )

player_score = 100

if player_score >= 50:
    print("congratulation, you passed the level!") #This line is indented

print("Game Over") # This line is not indented, so it always runs

warna = "biru"

if warna == "biru":
    print("wah sama saya juga suka warna itu")

    print("sampai jumpa")

age = int(input("How old are you?"))
if age >= 17:
    print("you are old enough to watch this movie")
else:
    print("sorry, this movie is for viewers 17 and older.")

nilai = 7

if nilai % 2 ==0:
    print("genap")
else:
    print("ganjil")


score = int(input("Enter your test score (0-100): "))

if score >= 90:
    print("Your grade is an A!")
elif score >= 80:
    print("Your grade is a B.")
elif score >=70:
    print("Your grade is a C.")
else:
    print("You need to study more!")

jam = 15

if jam < 12:
    print("selamat pagi")
elif jam <= 17:
    print("selamat siang/sore")
else:
    print("selamat malam")

age = 15
has_permission = True
if age >= 13 and has_permission == True:
    print("You can enter.") # This will run

has_key = True
knows_pasword = True
if has_key == True or knows_password == True:
    print("The door opens.") # This will run
is_raining = False
if not is_raining:
    print("it's a sunny day!") # This will run

age = 18
passed_test = True

if age >= 17 and passed_test == True:
        print("sudah bisa bikin SIM")


