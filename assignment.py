# assignment 
# ======================
# FUNCTIONS & SCOPE TASKS
# ======================

# 1
def task1_sum_of_two_numbers(a, b):
	result = a + b
	return result
print(task1_sum_of_two_numbers(10,5))
	


# 2
def task2_square_number(n):
	result = n * n
	return result
print(task2_square_number(5))	



# 3
def task3_greet_user(name):
	return f"hello {name}"
print(task3_greet_user("k9ine"))	
    


# 4
def task4_area_of_rectangle(length, width):
	area = length * width
	return area
print(task4_area_of_rectangle(10,5))	 
    
    


# 5
def task5_perimeter_of_square(side):
	perimeter = 4 * side
	return perimeter
print(task5_perimeter_of_square(10))	



# 6
def task6_celsius_to_fahrenheit(celsius):
	result = (celsius * 9/5) + 32
	return result
print(task6_celsius_to_fahrenheit(5))	



# 7
def task7_find_max(a, b, c):
	if a >= b and a >= c:
		return a
	elif b >= a and b >= c:
		return b
	else:
		return c
print(task7_find_max(10,20,30))				



# 8
def task8_even_or_odd(n):
	if n % 2 == 0:
		return "even"
	else:
		return "odd"
print(task8_even_or_odd(5))			



# 9
def task9_count_vowels(word):
	vowels = "a,e,i,o,u"
	count = 0
	for chart in word:
		if chart in vowels:
			count +=1
	return count		
print(task9_count_vowels("apple"))		


# 10
def task10_multiply_list(numbers):
	result = 1
	for num in numbers:
		result *= num
	return result	
print(task10_multiply_list([1,2,3,4]))		
    

# 11
def task11_reverse_string(text):
	result = f"{text[::-1]}"
	return result
print(task11_reverse_string("hello"))		


# 12
def task12_is_prime(n):
	if n < 1:
		return False
	for i in range(2,n):
		if n % i == 0:
			return False
	return True			
print(task12_is_prime(5))			
 

# 13
name = "local variable"
def task13_scope_demo():
	name = "global variable"
	print(name)
task13_scope_demo()
print(name)

# 14
def task14_sum_list(numbers):
	result = 0
	for num in numbers:
		result += num
	return result
print(task14_sum_list([1,2,3,4,5]))		


# 15
def task15_average_of_list(numbers):
	total = sum(numbers)
	count = len(numbers)
	average = total / count
	return average
print(task15_average_of_list([10,20,30,40]))	


# 16
def task16_factorial(n):
	result = 1
	for i in range(1,n+1):
		result *= i
	return result
print(task16_factorial(5))		

# 17
def task17_palindrome_check(word):
	if word == word[::-1]:
		return True
	else:
		return False	
print(task17_palindrome_check("madam"))		

# 18
def task18_convert_minutes_to_hours(minutes):
	hours = minutes // 60
	total_minutes = minutes % 60
	return f"{hours}hours  {total_minutes}minutes"
print(task18_convert_minutes_to_hours(30))	

# 19
def task19_find_min(numbers):
	smallest = numbers[0]
	for num in numbers:
		if num < smallest:
			smallest = num
	return smallest
print(task19_find_min([1,4,6,7,8]))			



# 20
def task20_simple_interest(principal, rate, time):
	si = (principal*rate*time)/100
	return si
print(task20_simple_interest(1000,5,2))	


# 21
def task21_calculator(a, b, operation):
	if operation == "+":
		return a + b
	elif operation == "-":
		return a-b
	elif operation == "*":
		return a*b
	elif operation == "/":
		return a/b
	else:
		return f"invalid operation"	
print(task21_calculator(10,20,"+"))					


# 22
def task22_string_length(text):
	count = 0
	for i in text:
		count +=1
	return count
print(task22_string_length("hello"))		
"""
    Task 22:
    Write a function that accepts a string
    and returns its length without using len().
"""
   



# 23
def task23_grade_student(score):
	if score < 0 or score > 100:
		return f"invalid score"
	if score >=70 and score <= 100:
		return f"grade: A"
	elif score >= 60 and score <= 69:
		return f"grade: B"
	elif score >=50 and score <=59:
		return f"grade: C"
	elif score >=40 and score <=40:
		return f"grade: D"
	elif score >= 30 and score <=39:
		return f"grade: E"
	elif score >= 0 and score <= 29:
		return f"grade: F"
	else:
		return "invalid score"	
print(task23_grade_student(50))							
"""
    Task 23:
    Write a function that accepts a score (0–100)
    and returns the grade based on this scale:
    A: 70–100
    B: 60–69
    C: 50–59
    D: 40–49
    E: 30–39
    F: 0–29
"""
  


# 24
def task24_swap_values(a, b):
	return (b,a)
print(task24_swap_values(10,20))

"""
    Task 24:
    Write a function that accepts two values
    and returns them swapped.
    Example: swap_values(3, 7) → (7, 3)
"""


# 25
counter = 0
def task25_scope_counter():
	global counter
	counter += 1
	return counter
print(task25_scope_counter())	
print(task25_scope_counter())
print(task25_scope_counter())
"""
    Task 25:
    Create a counter function that uses a global variable.
    Each time the function is called, it should increase
    the counter by 1 and print the current count.
    This demonstrates modifying global variables inside functions.
"""
   


# ================================
# ADDITIONAL 25 FUNCTION TASKS
# ================================

# 26
def task26_calculate_bmi(weight, height):
	bmi  = weight / (height**2)
	return f"{bmi:.2f}"
print(task26_calculate_bmi(10,20))	
"""
    Task 26:
    Write a function that accepts weight (kg) and height (m),
    and returns the Body Mass Index (BMI).
    Formula: BMI = weight / (height^2)
    Round the result to 2 decimal places.
"""



# 27
def task27_discounted_price(price, discount_percent):
	discount = (price*discount_percent) / 100
	return discount
print(task27_discounted_price(20,10))	
"""
    Task 27:
    Write a function that accepts an item's price and discount percentage,
    and returns the final price after discount.
    Example: discounted_price(1000, 20) → 800
"""



# 28
def task28_movie_ticket_price(age):
	if age < 12 :
		print(500)
	elif age < 18:
		print(700)
	elif age < 60:
		print(1000)	
	elif age >= 60:
		print("you are too old sir, you got your ticket back")
	else:
		print("invalid number")			
(task28_movie_ticket_price(70))		
"""
    Task 28:
    Write a function that determines ticket price based on age:
    - Age < 12: 500
    - 12 <= Age < 18: 700
    - 18 <= Age < 60: 1000
    - Age >= 60: 600
    Return the ticket price.
"""
  


# 29
def task29_shopping_total(prices):
	count = 0
	for price in prices:
		count += price
	return count
print(task29_shopping_total([1,2,3,4,5]))		
	
"""
    Task 29:
    Write a function that accepts a list of item prices
    and returns the total cost of all items.
"""
    


# 30
def task30_convert_to_seconds(hours, minutes, seconds):
	total_seconds = (hours*3600) + (minutes*60) + minutes
	return total_seconds
print(task30_convert_to_seconds(1,1,1))	
"""
    Task 30:
    Write a function that accepts hours, minutes, and seconds
    and converts the entire time to total seconds.
    Example: 1h 1m 1s → 3661 seconds
"""

'''
# 31
def task31_find_median(numbers):
    """
    Task 31:
    Write a function that accepts a list of numbers
    and returns the median value.
    (Hint: Sort the list first, then handle odd/even length cases.)
    """
    pass


# 32
def task32_parking_fee(hours):
    """
    Task 32:
    Write a function that calculates parking fees:
    - First 2 hours: 200 Naira flat
    - Every additional hour: 100 Naira
    Example: parking_fee(5) → 200 + 3*100 = 500
    """
    pass


# 33
def task33_word_count(sentence):
    """
    Task 33:
    Write a function that accepts a sentence
    and returns the number of words in it.
    Example: "I love Python" → 3
    """
    pass


# 34
def task34_capitalize_names(names):
    """
    Task 34:
    Write a function that accepts a list of names in lowercase
    and returns a new list with each name capitalized.
    Example: ["john", "mary"] → ["John", "Mary"]
    """
    pass


# 35
def task35_student_pass_fail(score):
    """
    Task 35:
    Write a function that accepts a student's score
    and returns "Pass" if score >= 50, otherwise "Fail".
    """
    pass


# 36
def task36_calculate_fine(days_late):
    """
    Task 36:
    Write a function that calculates library book fine:
    - First 5 days: 20 per day
    - 6–10 days: 50 per day
    - Beyond 10 days: 100 per day
    Example: calculate_fine(7) → 5*20 + 2*50 = 200
    """
    pass


# 37
def task37_convert_currency(amount, rate):
    """
    Task 37:
    Write a function that converts money from one currency to another
    using a given conversion rate.
    Example: convert_currency(100, 1500) → 150000
    """
    pass


# 38
def task38_gas_station_bill(liters, price_per_liter):
    """
    Task 38:
    Write a function that accepts the number of liters purchased
    and the price per liter, then returns the total cost.
    """
    pass


# 39
def task39_is_leap_year(year):
    """
    Task 39:
    Write a function that accepts a year and returns True if it is a leap year,
    otherwise False.
    Rule: Year divisible by 4 → leap year, but divisible by 100 → not leap,
    unless divisible by 400.
    """
    pass


# 40
def task40_password_strength(password):
    """
    Task 40:
    Write a function that checks password strength:
    - Length >= 8
    - Contains at least one digit
    - Contains at least one uppercase letter
    Return "Strong" if all conditions are met, otherwise "Weak".
    """
    pass


# 41
def task41_shirt_order(quantity, price_per_shirt, discount_threshold=10, discount_rate=0.1):
    """
    Task 41:
    Write a function to calculate the total price of a shirt order.
    - If quantity >= discount_threshold, apply discount_rate.
    Example: shirt_order(12, 2000) → discounted price
    """
    pass


# 42
def task42_find_mode(numbers):
    """
    Task 42:
    Write a function that finds the mode (most frequent number) in a list.
    If there are multiple modes, return any one of them.
    """
    pass


# 43
def task43_student_average(scores):
    """
    Task 43:
    Write a function that accepts a dictionary of subject:score
    and returns the student's average score.
    Example: {"math": 80, "english": 70} → 75.0
    """
    pass


# 44
def task44_calculate_age(current_year, birth_year):
    """
    Task 44:
    Write a function that accepts current year and birth year,
    and returns the age.
    Example: calculate_age(2025, 2000) → 25
    """
    pass


# 45
def task45_salary_after_tax(salary, tax_rate=0.15):
    """
    Task 45:
    Write a function that calculates net salary after deducting tax.
    Example: salary_after_tax(100000) → 85000
    """
    pass


# 46
def task46_water_bill(units):
    """
    Task 46:
    Write a function to calculate water bill based on units:
    - First 30 units → 50 per unit
    - Next 20 units → 75 per unit
    - Beyond 50 units → 100 per unit
    """
    pass


# 47
def task47_find_longest_word(sentence):
    """
    Task 47:
    Write a function that accepts a sentence
    and returns the longest word in it.
    Example: "I love programming" → "programming"
    """
    pass


# 48
def task48_banking_withdraw(balance, withdraw_amount):
    """
    Task 48:
    Write a function to simulate ATM withdrawal.
    - If withdraw_amount <= balance, return new balance
    - Otherwise return "Insufficient funds"
    """
    pass


# 49
def task49_calculate_grade_point(score):
    """
    Task 49:
    Write a function that converts score (0–100) into grade points:
    - 70–100 → 5
    - 60–69 → 4
    - 50–59 → 3
    - 45–49 → 2
    - 40–44 → 1
    - <40 → 0
    """
    pass


# 50
def task50_weather_advice(temperature, raining):
    """
    Task 50:
    Write a function that gives advice based on weather:
    - If raining → "Take an umbrella"
    - Else if temperature > 30 → "Wear light clothes"
    - Else if temperature < 15 → "Wear a jacket"
    - Else → "Weather is fine"
    """
    pass
    '''
