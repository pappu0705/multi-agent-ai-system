import tkinter as tk
from tkinter import messagebox
import re  # Used for advanced decimal point handling in button_click

# Calculator class definition
class Calculator:
    def __init__(self, master):
        """
        Initializes the Calculator application with its GUI elements and logic.
        :param master: The root Tkinter window.
        """
        self.master = master
        master.title("Calculator")
        master.resizable(False, False)  # Make the window non-resizable for a consistent look

        # StringVar to hold the current expression or result displayed on the screen
        self.current_expression = tk.StringVar()
        self.current_expression.set("")  # Initialize with an empty string

        # Entry widget for displaying the expression/result
        # Features: right-justified text, large font, distinct border, and set as readonly.
        # `readonlybackground` ensures it looks visually distinct when readonly.
        self.display = tk.Entry(master, textvariable=self.current_expression,
                                justify='right', font=('Arial', 24), bd=10, relief='groove',
                                state='readonly', readonlybackground='#F0F0F0') # Light gray background for display
        # Place the display entry widget at the top, spanning all 4 columns
        self.display.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=5, pady=5)

        # Define button layout: (text, row, column, is_operator_for_color, is_special_for_color)
        # These flags help categorize buttons for consistent styling.
        buttons = [
            # Row 1: Clear, Delete, Parentheses
            ('C', 1, 0, False, True), ('DEL', 1, 1, False, True), ('(', 1, 2, False, True), (')', 1, 3, False, True),
            # Row 2: Numbers 7-9, Division
            ('7', 2, 0, False, False), ('8', 2, 1, False, False), ('9', 2, 2, False, False), ('/', 2, 3, True, False),
            # Row 3: Numbers 4-6, Multiplication
            ('4', 3, 0, False, False), ('5', 3, 1, False, False), ('6', 3, 2, False, False), ('*', 3, 3, True, False),
            # Row 4: Numbers 1-3, Subtraction
            ('1', 4, 0, False, False), ('2', 4, 1, False, False), ('3', 4, 2, False, False), ('-', 4, 3, True, False),
            # Row 5: Number 0, Decimal, Equals, Addition
            ('0', 5, 0, False, False), ('.', 5, 1, False, True), ('=', 5, 2, False, True), ('+', 5, 3, True, False)
        ]

        # Configure default button styles for a modern look
        btn_font = ('Arial', 18, 'bold')
        btn_padx = 10  # Horizontal padding within buttons
        btn_pady = 10  # Vertical padding within buttons

        # Create and place buttons on the grid
        for (text, row, col, is_operator, is_special) in buttons:
            if text == '=':
                # Equals button styling (green background, white text)
                button = tk.Button(master, text=text, font=btn_font,
                                   padx=btn_padx, pady=btn_pady,
                                   command=self.button_equals, bg='#28a745', fg='white', # Bootstrap success green
                                   activebackground='#218838', activeforeground='white')
            elif text == 'C':
                # Clear button styling (red background, white text)
                button = tk.Button(master, text=text, font=btn_font,
                                   padx=btn_padx, pady=btn_pady,
                                   command=self.button_clear, bg='#dc3545', fg='white', # Bootstrap danger red
                                   activebackground='#c8232c', activeforeground='white')
            elif text == 'DEL':
                # Delete button styling (yellow background, black text)
                button = tk.Button(master, text=text, font=btn_font,
                                   padx=btn_padx, pady=btn_pady,
                                   command=self.button_delete, bg='#ffc107', fg='black', # Bootstrap warning yellow
                                   activebackground='#e0a800', activeforeground='black')
            else:
                # For regular number, operator, or special character buttons
                button = tk.Button(master, text=text, font=btn_font,
                                   padx=btn_padx, pady=btn_pady,
                                   command=lambda t=text: self.button_click(t)) # Use lambda to pass character
                if is_operator:
                    # Operator button styling (blue background, white text)
                    button.config(bg='#007bff', fg='white', # Bootstrap primary blue
                                  activebackground='#0069d9', activeforeground='white')
                elif is_special:
                    # Special character button styling (gray background, white text)
                    button.config(bg='#6c757d', fg='white', # Bootstrap secondary gray
                                  activebackground='#545b62', activeforeground='white')
                else:  # Numbers
                    # Number button styling (light gray background, black text)
                    button.config(bg='#e9ecef', fg='black', # Light background
                                  activebackground='#dae0e5', activeforeground='black')
            
            # Place the button on the grid
            button.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)

        # Configure row and column weights so buttons expand proportionally when the window is resized
        for i in range(1, 6):  # Rows for buttons (from row 1 to 5)
            master.grid_rowconfigure(i, weight=1)
        for i in range(4):  # Columns (from column 0 to 3)
            master.grid_columnconfigure(i, weight=1)

    def button_click(self, char):
        """
        Handles clicks on number, operator, and special character buttons.
        Appends the character to the current expression, with some input validation for better UX.
        """
        current = self.current_expression.get()

        # Handle decimal point logic
        if char == '.':
            # If expression is empty or ends with an operator/open parenthesis,
            # prepend "0" to form a valid decimal like "0.5"
            if not current or current[-1] in ['+', '-', '*', '/', '(']:
                self.current_expression.set(current + "0.")
                return
            
            # Check the last number segment for an existing decimal point.
            # Use regex to split by operators and parentheses to isolate the current number.
            parts = re.split(r'([+\-*/()])', current)
            last_segment = parts[-1] if parts else '' # Get the last part (potential number)

            if '.' in last_segment:
                return  # Prevent multiple decimals in the same number segment
        
        # Handle operator input (+, -, *, /)
        operators = ['+', '-', '*', '/']
        last_char = current[-1:] if current else ''

        if char in operators:
            # If the display is empty, only allow '-' to start a negative number
            if not current:
                if char == '-':
                    self.current_expression.set(char)
                return
            
            # If the last character is an operator, replace it with the new one for convenience.
            # Exception: allow '(-' for negative numbers or expressions within parentheses.
            if last_char in operators and not (last_char == '(' and char == '-'):
                self.current_expression.set(current[:-1] + char)
                return
            
        # Handle leading zeros for numbers (e.g., prevent "00", but allow "0.5")
        # If current is "0" (and not part of "0.") and a non-zero digit is pressed, replace "0".
        if current == '0' and char.isdigit() and char != '0' and '.' not in current:
            self.current_expression.set(char)
            return
        
        # Prevent sequences like "00", "(00", or "5+00"
        # This checks if the last number segment is just "0" and another "0" is pressed.
        if char == '0':
            parts = re.split(r'([+\-*/()])', current)
            last_segment = parts[-1] if parts else ''
            if last_segment == '0' and '.' not in last_segment: # Allow "0.0" but not "00"
                return

        # Prevent starting an expression with invalid operators like '*', '/', ')' or '+'
        # (Minus '-' is handled above for negative numbers)
        if not current and char in ['*', '/', ')', '+']:
            return

        # If all checks pass, append the character to the expression
        self.current_expression.set(current + str(char))

    def button_clear(self):
        """
        Clears the entire display by setting the expression to an empty string.
        """
        self.current_expression.set("")

    def button_delete(self):
        """
        Deletes the last character from the display's current expression.
        """
        current = self.current_expression.get()
        self.current_expression.set(current[:-1]) # Slices off the last character

    def button_equals(self):
        """
        Evaluates the expression currently in the display and shows the result.
        Handles various potential errors like ZeroDivisionError and SyntaxError
        using Python's built-in `eval()` function.
        """
        try:
            expression = self.current_expression.get()
            
            # Prevent evaluating an empty or whitespace-only expression
            if not expression.strip():
                return

            # Replace 'x' with '*' if it was somehow entered (buttons use '*')
            expression = expression.replace('x', '*')

            # Evaluate the expression string.
            # Note: `eval()` can be dangerous with untrusted input. For this simple calculator
            # where input is controlled by buttons (numbers, basic operators, parentheses),
            # the risk is minimal.
            result = str(eval(expression))
            self.current_expression.set(result)

        except ZeroDivisionError:
            # Handle division by zero error gracefully
            messagebox.showerror("Error", "Cannot divide by zero!")
            self.current_expression.set("")  # Clear expression on error
        except SyntaxError:
            # Handle invalid expression syntax (e.g., unmatched parentheses, invalid operations)
            messagebox.showerror("Error", "Invalid expression!")
            self.current_expression.set("")  # Clear expression on error
        except Exception as e:
            # Catch any other unexpected errors during evaluation
            messagebox.showerror("Error", f"An unexpected error occurred: {e}")
            self.current_expression.set("")  # Clear expression on error

# Main block to create and run the calculator application
if __name__ == "__main__":
    root = tk.Tk()  # Create the main Tkinter window
    my_calculator = Calculator(root)  # Instantiate the Calculator class
    root.mainloop()  # Start the Tkinter event loop, which keeps the window open and responsive