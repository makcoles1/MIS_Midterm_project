# Import the tkinter library. Use tk as a shorter name for tkinter.
import tkinter as tk
from tkinter import messagebox

# Global lists to hold the employee record data
employee_names = []
employee_depts = []
employee_statuses = []

# Creating the main application window. Expanded width parameter to 670 to guarantee plenty of list column space.
window = tk.Tk()
window.title("CCSU HR - Employee Record System")
window.geometry("670x700")
window.resizable(False, False)
window.configure(bg="#f4f6f9")

# Variable to keep track of the option selected in OptionMenu
value_inside = tk.StringVar(window)
value_inside.set("Select Department")

# Checkbuttons are independent on/off selections. BooleanVar tracks each choice.
status_var = tk.BooleanVar(window)
status_var.set(False)

# Variable to keep track of the selected row index for editing
selected_index = -1


def validate_input():
    # use .get() to retrieve the value entered or selected by the user in a widget
    name_check = name_entry.get().strip()
    dept_check = value_inside.get()
    if name_check == "":
        messagebox.showerror("Validation Error", "Employee Name field cannot be empty.")
        return False
    elif dept_check == "Select Department" or dept_check == "":
        messagebox.showerror("Validation Error", "Please select a valid department from the menu.")
        return False
    else:
        return True


def clear_input_fields():
    global selected_index
    name_entry.delete(0, tk.END)
    value_inside.set("Select Department")
    status_var.set(False)
    record_listbox.selection_clear(0, tk.END)
    selected_index = -1


def display_employee_records():
    record_listbox.delete(0, tk.END)
    # Use a for loop to go through the items
    for i in range(len(employee_names)):
        name = employee_names[i]
        dept = employee_depts[i]
        status = employee_statuses[i]
        # Adjusted alignment parameters to ensure columns match up nicely
        display_str = f"Name: {name:<14} | Dept: {dept:<24} | Status: {status}"
        record_listbox.insert(tk.END, display_str)


def add_employee():
    if validate_input():
        name = name_entry.get().strip()
        dept = value_inside.get()
        if status_var.get():
            status = "Full-Time"
        else:
            status = "Part-Time"
        employee_names.append(name)
        employee_depts.append(dept)
        employee_statuses.append(status)
        display_employee_records()
        clear_input_fields()
        messagebox.showinfo("Success", "Employee record successfully added.")


def load_selected_info(event=None):
    global selected_index
    if event is not None:
        pass

    selected = record_listbox.curselection()
    if selected:
        # Pull out the first number position index using index zero syntax matching slide Section 3.7
        selected_index = int(selected[0])
        name_entry.delete(0, tk.END)
        name_entry.insert(0, employee_names[selected_index])
        value_inside.set(employee_depts[selected_index])
        if employee_statuses[selected_index] == "Full-Time":
            status_var.set(True)
        else:
            status_var.set(False)


def edit_employee():
    global selected_index
    if selected_index == -1:
        messagebox.showerror("Selection Error", "Please select an employee record from the listbox to edit.")
        return
    if validate_input():
        name = name_entry.get().strip()
        dept = value_inside.get()
        if status_var.get():
            status = "Full-Time"
        else:
            status = "Part-Time"
        employee_names[selected_index] = name
        employee_depts[selected_index] = dept
        employee_statuses[selected_index] = status
        display_employee_records()
        clear_input_fields()
        messagebox.showinfo("Success", "Employee record updated successfully.")


def close_application():
    window.destroy()


# Create a Label with bold Arial font, size 16
title_label = tk.Label(window, text="Employee Record System", font=("Arial", 16, "bold"), bg="#f4f6f9", fg="#2c3e50")
title_label.pack(pady=(15, 10))

# Create a Frame to organize the form widgets.
form_frame = tk.Frame(window, bg="#f4f6f9")
form_frame.pack(pady=10, padx=20, fill="x")

# Create a Label with a groove border style and internal padding
name_label = tk.Label(form_frame, text="Employee Name:", font=("Arial", 10, "bold"), relief="groove", borderwidth=2,
                      bg="#e9ecef", fg="black", anchor="w", padx=5)
name_label.grid(row=0, column=0, sticky="ew", padx=8, pady=8, ipadx=5, ipady=3)

# Create an Entry widget for user input with explicit white background and dark text.
name_entry = tk.Entry(form_frame, font=("Arial", 11), borderwidth=2, bg="white", fg="black", insertbackground="black")
name_entry.grid(row=0, column=1, sticky="ew", padx=8, pady=8, ipady=3)

# Create a Department Label
dept_label = tk.Label(form_frame, text="Department:", font=("Arial", 10, "bold"), relief="groove", borderwidth=2,
                      bg="#e9ecef", fg="black", anchor="w", padx=5)
dept_label.grid(row=1, column=0, sticky="ew", padx=8, pady=8, ipadx=5, ipady=3)

options_list = ["Human Resources", "Finance", "Information Technology", "Marketing", "Operations"]
# Create the optionmenu widget with clean white background styling.
question_menu = tk.OptionMenu(form_frame, value_inside, *options_list)
question_menu.config(font=("Arial", 10), borderwidth=2, bg="white", fg="black", activebackground="#e9ecef",
                     activeforeground="black")
question_menu.grid(row=1, column=1, sticky="ew", padx=8, pady=8)

# Create an Employment Status Label with explicit black text coloring configured
status_label = tk.Label(form_frame, text="Employment Status:", font=("Arial", 10, "bold"), relief="groove",
                        borderwidth=2, bg="#e9ecef", fg="black", anchor="w", padx=5)
status_label.grid(row=2, column=0, sticky="ew", padx=8, pady=8, ipadx=5, ipady=3)

# Create a Checkbutton widget.
status_check = tk.Checkbutton(form_frame, text="Full-Time (Uncheck for Part-Time)", variable=status_var,
                              font=("Arial", 10), bg="#f4f6f9", fg="black", activebackground="#f4f6f9",
                              activeforeground="black")
status_check.grid(row=2, column=1, sticky="w", padx=8, pady=8)

form_frame.columnconfigure(1, weight=1)

# Create a Frame to hold the two buttons.
actions_frame = tk.Frame(window, bg="#f4f6f9")
actions_frame.pack(pady=10)

# Pass the function name, not a function call, to command.
add_btn = tk.Button(actions_frame, text="Add Employee", command=add_employee, font=("Arial", 10, "bold"), fg="black",
                    width=15, borderwidth=3)
add_btn.pack(side="left", padx=10, pady=5, ipady=3)

edit_btn = tk.Button(actions_frame, text="Edit Employee", command=edit_employee, font=("Arial", 10, "bold"), fg="black",
                     width=15, borderwidth=3)
edit_btn.pack(side="left", padx=10, pady=5, ipady=3)

# Label identifying the employee record display area
display_label = tk.Label(window, text="Employee Record Display", font=("Arial", 11, "bold"), bg="#f4f6f9", fg="#2c3e50")
display_label.pack(pady=(15, 2))

# Create a Frame to hold the Listbox and Scrollbar.
list_frame = tk.Frame(window, borderwidth=2, relief="sunken")
list_frame.pack(pady=5, padx=20, fill="both", expand=True)

# Create a vertical Scrollbar connected to the Listbox.
scrollbar = tk.Scrollbar(list_frame, orient="vertical")
scrollbar.pack(side="right", fill="y")

# Create a Listbox widget with a forced clear background style.
record_listbox = tk.Listbox(list_frame, font=("Courier", 10), yscrollcommand=scrollbar.set, selectmode="browse",
                            borderwidth=0, bg="white", fg="black")
record_listbox.pack(side="left", fill="both", expand=True)
scrollbar.config(command=record_listbox.yview)

# Bind <<ListboxSelect>> to react immediately when selection changes.
record_listbox.bind('<<ListboxSelect>>', load_selected_info)

# Submit button to quit
quit_btn = tk.Button(window, text="Quit", command=close_application, font=("Arial", 10, "bold"), fg="black", width=12,
                     borderwidth=3)
quit_btn.pack(pady=20, ipady=3)

# Start the Tkinter main event loop.
window.mainloop()