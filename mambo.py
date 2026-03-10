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
    # Temporary just to clear the box and insert the new text
    result_text.delete(1.0, tk.END)
    result_text.insert(tk.END, text)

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
    # cause fhey aitn done 
    # we force n=5 and write a quick inline combination formula just to test the ui
    n = 5 
    
    rows = []
    for i in range(n + 1):
        row = []
        for j in range(i + 1):
            temp_combo = calculate_factorial(i) // (calculate_factorial(j) * calculate_factorial(i - j))
            row.append(str(temp_combo))
        rows.append("   ".join(row))
        
    max_width = len(rows[-1])
    
    triangle_text = ""
    for row_str in rows:
        triangle_text += row_str.center(max_width) + "\n"
        
    display_result(triangle_text)

def calc_binomial():
    pass

# --- GUI Setup ---
root = tk.Tk()
root.title("Combinatorics Calculator")
root.geometry("650x500")

# Input Frame
input_frame = tk.Frame(root)
input_frame.pack(pady=20)

# Row 0: N and R
tk.Label(input_frame, text="N:").grid(row=0, column=0, padx=5)
entry_n = tk.Entry(input_frame, width=8)
entry_n.grid(row=0, column=1, padx=5)

tk.Label(input_frame, text="R:").grid(row=0, column=2, padx=5)
entry_r = tk.Entry(input_frame, width=8)
entry_r.grid(row=0, column=3, padx=5)

# Button Frame
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

tk.Button(button_frame, text="Permutation", command=calc_permutation).grid(row=0, column=0, padx=5, pady=5)
tk.Button(button_frame, text="Combination", command=calc_combination).grid(row=0, column=1, padx=5, pady=5)
# Danke gpt
tk.Button(button_frame, text="Pascal's Triangle", command=generate_pascal).grid(row=1, column=0, padx=5, pady=5)


# Result Frame
result_frame = tk.Frame(root)
result_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)

result_text = tk.Text(result_frame, font=("Courier", 12), height=10)
result_text.pack(fill=tk.BOTH, expand=True)
result_text.config(state=tk.DISABLED)

root.mainloop()
