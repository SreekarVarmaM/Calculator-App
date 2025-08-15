import tkinter as tk

# Function to handle button click event
def show_output():
    user_input = entry.get()  # Get input from the entry widget
    output_label.config(text=f"Hello, {user_input}!")  # Display output in label

# Create main window
root = tk.Tk()
root.title("Input and Output Example")
root.geometry("300x150")

# Create a label for instructions
input_label = tk.Label(root, text="Enter your name:")
input_label.pack(pady=5)

# Create an entry widget for user input
entry = tk.Entry(root)
entry.pack(pady=5)

# Create a button to trigger the processing
submit_button = tk.Button(root, text="Submit", command=show_output)
submit_button.pack(pady=5)

# Create a label to display the output
output_label = tk.Label(root, text="")
output_label.pack(pady=5)

# Run the GUI event loop
root.mainloop()
