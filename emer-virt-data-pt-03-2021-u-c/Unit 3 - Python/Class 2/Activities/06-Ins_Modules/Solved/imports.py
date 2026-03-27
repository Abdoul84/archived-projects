# Import the random and string Module
import random
import string


text = "my name is aman garg"

string.capwords(text)
# Utilize the string module's custom method: ".ascii_letters"

print(string.ascii_letters)



# Specify the three options
options = ["r", "p", "s"]
computer_choice = random.choice(options)

# Utilize the random module's custom method randint
## Return a random integer N such that a <= N <= b. Alias for randrange(a, b+1).
for x in range(10):
    print(random.randint(1, 10))




## There are many modules 
## https://docs.python.org/3/py-modindex.html