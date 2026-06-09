import re, random
'''
loop = True
password = ""
while loop == True:
    password = input("Please enter a password: ")
    if len(password) < 8:
        print("Password must be at least 8 characters long.")
    elif not re.search(r'[A-Z]', password):
        print("Password must contain at least one capital letter.")
    elif not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        print("Password must contain at least one special character.")
    elif not re.search(r'[0-9]', password):
        print("Password must contain at least one number")
    else:
        print("Password accepted!")
        loop = False
'''
#task 1
numbers = [12, 7, 25, 30, 18, 5, 40, 9]
secret_code_1 = 0
for n in numbers:
    if n % 2 == 0:
        secret_code_1 += n
print(secret_code_1)

# task 2
words = ["python", "is", "fun", "when", "you", "practice"]
secret_code_2 = "".join(word[0] for word in words)
print(secret_code_2.upper())

# task 3
keys = ["red", "blue", "green", "yellow", "purple"]
key = random.choice(keys)
attempts = 3
for n in range(3):
    print("You currently have " + str(attempts) + " attempts. Please pick from this list\n" + str(keys))
    guess = input("Please select one of the options: ")
    attempts -= 1
    if guess == key:
        print("Unlocked")
        break
    else:
        print("Locked")
        if attempts == 0:
            raise SystemExit  # FIX 2: actually raises the exception to exit

# task 4
scores = {
    "Ada": 85,
    "Ben": 72,
    "Cynthia": 91,
    "David": 64,
    "Eva": 78
}

top_student = max(scores, key=scores.get)
top_score = scores[top_student]
average = sum(scores.values()) / len(scores)
passed = sum(1 for s in scores.values() if s >= 70)

print("Top student:     " + top_student + " (" + str(top_score) + ")")
print("Class average:   " + str(round(average, 1)))
print("Students passed: " + str(passed) + "/" + str(len(scores)))

# Final code
FinalCode = input("Please input the combined codes in the format code1-code2-code3-code4: ")
expected = str(secret_code_1) + "-" + secret_code_2.upper() + "-" + key + "-" + top_student + "-" + str(top_score) + "-" + str(passed)
if FinalCode == expected:
    print("Well done you have escaped!")
else:
    print("You have not escaped.")