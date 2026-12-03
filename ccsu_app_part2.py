# Import the tkinter, Pillow, and pandas libraries
import tkinter as tk
from tkinter import Label, Button
from PIL import ImageTk, Image
import pandas as pd

# Create the main application window
window = tk.Tk()
window.title('CCSU Mobile App')
window.geometry("550x700")
window.resizable(False, False)
window.configure(bg='light blue')

# Load and display the logo using standard Pillow (student-level approach)
try:
    img = Image.open('logo1.PNG')
    img = img.resize((100, 100))
    logo = ImageTk.PhotoImage(img)
    logoLabel = Label(window, image=logo, bg='light blue')
    logoLabel.place(x=10, y=5)
except FileNotFoundError:
    logoLabel = Label(window, text="[CCSU LOGO]", font=("Arial", 11, "bold"), bg="light blue", fg="#003366")
    logoLabel.place(x=20, y=35)

# Create the main header label
header_label = Label(window, text="Central Connecticut State University", font=("Arial", 13, "bold"), bg='light blue', fg="#003366")
header_label.place(x=140, y=40)

# Load CSV data using try/except exception handling matching class notes
try:
    calendar_file = "CCSU_Fall_2026_Academic_Calendar.csv"
    data_file = pd.read_csv(calendar_file)
except FileNotFoundError:
    data_file = pd.DataFrame({'CalendarDate': [], 'Buildings': [], 'FacultyName': []})

# Label used to display results with text wrapping
lb = Label(window, justify="left", font=("Arial", 10), bg="white", fg="black", relief="solid", borderwidth=1,
           anchor="nw", padx=10, pady=10, wraplength=450)
lb.place(x=30, y=220, width=490, height=440)

# Function to update the display label text
def update_display(text_content):
    lb.config(text=text_content)

# Button 1: Calendar function
def calender():
    df = pd.DataFrame(data_file, columns=['CalendarDate'])
    selected_rows = df[~df['CalendarDate'].isnull()]
    update_display(selected_rows.to_string(index=False))

# Button 2: Buildings function
def building():
    df = pd.DataFrame(data_file, columns=['Buildings'])
    selected_rows = df[~df['Buildings'].isnull()]
    update_display(selected_rows.to_string(index=False))

# Button 3: Faculty function
def faculty():
    df = pd.DataFrame(data_file, columns=['FacultyName'])
    selected_rows = df[~df['FacultyName'].isnull()]
    update_display(selected_rows.to_string(index=False))

# Button 4: School of Business departments function
def business_list():
    output_text = (
        "School of Business Departments:\n"
        " - Accounting\n"
        " - Finance\n"
        " - Management & Organization\n"
        " - Marketing\n"
        " - Management Information Systems (MIS)\n"
        " - Business Analytics"
    )
    update_display(output_text)

# Button 5: MIS Department courses function
def business_dept():
    output_text = (
        "MIS Department Core Courses:\n"
        " - Intro to MIS\n"
        " - Database Management\n"
        " - Systems Analysis & Design\n"
        " - Business Analytics / Data Visualization\n"
        " - Networks & Information Security\n"
        " - Project Management\n"
        " - Python for Business Applications"
    )
    update_display(output_text)

# GUI Button Layout Placements (Two-row layout combining Part 1 and Part 2 features)
button1 = Button(window, text='Calendar', command=calender, bg="light green", activebackground="#98fb98",
                 font=("Arial", 9, "bold"), width=9)
button1.place(x=110, y=120)

button2 = Button(window, text='Buildings', command=building, bg="light green", activebackground="#98fb98",
                 font=("Arial", 9, "bold"), width=9)
button2.place(x=200, y=120)

button3 = Button(window, text='Faculty', command=faculty, bg="light green", activebackground="#98fb98",
                 font=("Arial", 9, "bold"), width=9)
button3.place(x=290, y=120)

button4 = Button(window, text='School of Business', command=business_list, bg="light green", activebackground="#98fb98",
                 font=("Arial", 9, "bold"), width=15)
button4.place(x=110, y=160)

button5 = Button(window, text='MIS Department', command=business_dept, bg="light green", activebackground="#98fb98",
                 font=("Arial", 9, "bold"), width=15)
button5.place(x=245, y=160)

# Start the Tkinter main event loop
window.mainloop()