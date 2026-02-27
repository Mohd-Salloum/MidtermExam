#Question 1:

import random
random_numbers = []
for i in range(10):
    random_numbers.append(random.randint(1, 100))
for i in range(len(random_numbers)):
    if random_numbers[i] > 50:
        random_numbers[i] = random.randint(20, 30)
    elif random_numbers[i] < 50:
        random_numbers[i] = "XX"
print(random_numbers)

#Question 2:
def longest_un_word(filename):
    fp = open(filename, "r")
    longest_word = ""
    for line in fp:
        line = line.rstrip()
        words = line.split()
        for word in words:
            if word.startswith("un"):
                if len(word) > len(longest_word):
                    longest_word = word

    fp.close()

    return longest_word

#Question 4:
def palindrome(word):
    if word == word[::-1]:
        return True
    else:
        return False

#Question 6:

import datetime

a = 3
b = 4
today = datetime.datetime.today()
day_of_week = today.weekday()
month_of_year = today.month
a = a + day_of_week
b += month_of_year

print(a)
print(b)
c = a + b
print(c)
d = "abc" * (c // 3)
print(d)

#Question 8:
def is_valid_url(url):
    if type(url) != str:
        return False
    if " " in url:
        return False
    if not (url.startswith("http://") or url.startswith("https://")):
        return False
    if url.startswith("http://"):
        url = url[7:]
    else:
        url = url[8:]
    if "." not in url:
        return False
    if url.startswith(".") or url.endswith("."):
        return False

    return True

#Question 9:
def days_since_birthday(birthday):

    parts = birthday.split("-")

    day = int(parts[0])
    month = int(parts[1])
    birth_year = int(parts[2])

    current_year = 2026
    start_year = birth_year + 1
    end_year = current_year - 1

    total_days = 0

    for year in range(start_year, end_year + 1):
        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            total_days += 366
        else:
            total_days += 365

    return total_days
print(days_since_birthday("14-03-2006"))

