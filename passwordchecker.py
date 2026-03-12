# First importing REGEX LIBRARY
import re

# Now let the user enter a password
password = input("Enter a password: ")

# let us make a condition's:
# Length, uppercase, lowercase, numbers, special character
length = len(password) >= 8
uppercase = re.search(r"[A-Z]", password)
lowercase = re.search(r"[a-z]", password)
number = re.search(r"[0-9]", password)
special = re.search(r"[!@#$%^&*()'.?\":{}|<>]", password)

# Now create a score system using if else condition loop
score = 0

if length:
    score +=1
if uppercase:
    score +=1
if lowercase:
    score +=1
if number:
    score +=1
if special:
    score +=1

if score <=2:
    strength = "Your password is weak" + " \033[1mRETRY WITH STRONG ONE\033[0m"
    

    
elif score == 3 or score == 4:
    strength = "Your password is medium level" + " \033[1mRETRY TO BE MORE SECURE\033[0m"
else: 
    strength =  "Strong Password Detected"
    
# output     
print("Strength:", strength)

    