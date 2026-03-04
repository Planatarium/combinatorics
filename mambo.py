import tkinter as tk
from tkinter import messagebox

# --- Math Functions ---
def calculate_factorial(num):
    """find factorial of the given number"""
    if num == 0 or num == 1:
        return 1
    
    result = 1
    for i in range(2, num + 1):
        result *= i
    return result

def combination(n, r):
    """finds nCr """
    # Get factorials for n, r, and (n - r)
    # Return the result with the formula n! // (r! * (n - r)!)
    pass

def permutation(n, r):
    """finds nPr """
    # Get factorials for n and (n - r)
    # Return the result with the formula n! // (n - r)!
    pass

# --- Error handling ---
def get_n():
    """gets and validates the n input from the gui"""
    # Use entry_n.get() to get the text from the screen
    # Use a 'try' to convert that text into an integer
    # If the number is negative (< 0), 'raise ValueError'
    # Use an 'except' block to catch errors
    #    - Show an error messagebox, messagebox.showerror("Error", "Message here")
    #    - Return None
    # If everything is correct, return the integer n
    pass

def get_n_r():
    """gets and validates both n and r inputs"""
    # Get the text from entry_n and use 'try' to convert to an integer
    # If it's negative or not a number, show error and return (None, None)
    # Do the same as above for 'r' 
    # Check if r > n
    # If r is bigger than n, show error and return (None, None)
    # If all checks pass, return n, r
    pass

def display_result(text):
    """updates the text box with the final output"""

    pass

# --- Button Functions ---
def calc_permutation():
    # Call our get_n_r() function to get the numbers
    # Check if the numbers are NOT None (meaning the data was typed correctly)
    # If valid, call the permutation(n, r) function to get the answer
    # Pass that answer into display_result()
    pass

def calc_combination():
    # Call get_n_r() function to get the numbers
    # Check if the numbers are NOT None (meaning the idata was typed correctly)
    # If valid, call the combination(n, r) function to get the answer
    # Pass that answer into display_result()
    pass

def generate_pascal():

    pass

def calc_binomial():

    pass

# --- GUI Setup ---
root = tk.Tk()
root.title("Combinatorics Calculator")
root.geometry("650x500")

# Input Frame

# Row 0: N and R

# Row 1: Binomial Terms

# Button Frame

# Result Frame

root.mainloop()
