import math
import random
import string
'''
    Given a positive integer value, calculate the factorial of the integer
    Args:
        num (int): the integer value
    Returns
        int: the factorial of the input
    Raises:
        ValueError: If the provided parameter is negative
        TypeError: If the provided parameter is not an integer
        
    The factorial of a positive integer is defined to be the product of all positive integers less than or equal to the integer.  For instance, 3 factorial is equal to 6 because 3x2x1=6.  You are to write a function that calculates the factorial of a number'''
def fact(n):
    if not isinstance(n, int):
        raise TypeError("Input must be an integer")
    if n < 0:
        raise ValueError("Factorial not defined")
    
    return 1 if (n==1 or n==0) else n * fact(n - 1) 

num = 6
print(fact(num)) 
print("^ffraicntioraial is done^")

'''Remove the duplicate elements from a list while preserving order.
Args:
    1st (list): the input list.
    
Returns: 
    list: A new list without duplicates
    Write a function remove_duplicates(lst) that takes a list and returns a new list with duplicates removed, keeping the original order.  The original list should be maintianed.'''
def remove_duplicates(lst):
    seen = set()
    result = []

    for item in lst:
        if item not in seen:
            seen.add(item)
            result.append(item)

    return result
nums = [0,1,2,3,4,5,6,1,4,6,7,5,7,8,9,10]
print(remove_duplicates(nums))
print(nums)
"""
Reverse the order of words in a sentence.
Parameters:
sentence (str): A string with words separated by spaces.
Returns:
str: The words in reversed order as a string
"""
def reverse_words(sentence):
    words = sentence.split()
    reverse_words = words[::-1]
    return " ".join(reverse_words)

print(reverse_words("I AM THE REVERSAL RACCOON"))


"""Given a filename for a file containing a list of doubles, calculate the average. Any non-numeric values in the file are ignored. If the file contains only non-numeric values return 0.
Args:
    filename (str): the name of the file
Returns:
    float: the average of all doubles in the file
Raises
    FileNotFoundError if file isn't located
You have been provided with a file called “numbers.txt” which should contain floating point values, one value per line. Write a function that reads in this file and finds the average. Be sure to handle File
and Value exceptions within your function
"""
def calculate_avg(filename):
    try:
        with open(filename, "r") as file:
            values =[]
            for line in file:
                try:
                    num = float(line.strip())
                    values.append(num)
                except ValueError:
                    continue

            return sum(values) / len(values) if values else 0.0
    except FileNotFoundError:
        raise FileNotFoundError(f"File '(filenmae)' not found.")
    
print(calculate_avg("numbers.txt"))

"""
Rolls a pair of dice until doubles are rolled
Returns:
tuple: (the number of rolls it took to roll doubles, value on each of the die)
Write a function 'doubles' that simulates rolling a pair of dice until doubles are rolled. The function should return a tuple of the number of rolls that occurred before doubles were rolled and the face
value of the dice when doubles was rolled
"""
def double(): #imported random for this function
    rolls = 0
    while True:
        die1 = random.randint(1,6)
        die2 = random.randint(1,6)
        rolls += 1
        if die1 == die2:
            return (rolls, die1)
print(double())

""" 
Takes two lists and builds a dictionary of key-value pairs.
The first provided list is a list of keys,
and the second list contains the values that associate with the keys.

Args:
keys (List): the list of keys
values (List): the list of values
Returns:
dict: the dictionary of key value pairs

Write a function build_dictionary that takes a list of keys and a list of values and creates adictionary of key value pairs. You can assume the lists are the same length
"""

def build_dictionary(keys, values):
    return dict(zip(keys, values))

keys = ["aba", "baaad", "cass", "cass", "build"]
values = [1, 2, 3, 4, 5]
print(build_dictionary(keys, values))

"""
Write a function word_frequency(sentence) that returns a dictionary where the keys are
words and the values are the number of times each word appears. Assume words are separated by
spaces and punctuation can be ignored

Count how many times each word appears in a sentence.
Parameters:
sentence (str): Input sentence (punctuation ignored).
Returns:
dict: Dictionary with words as keys and frequencies as values.

"""

