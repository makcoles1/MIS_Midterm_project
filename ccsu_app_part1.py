# Import the tkinter, Pillow, and pandas libraries
import tkinter as tk
from tkinter import Label, Button
from PIL import ImageTk, Image
import pandas as pd

# Create the main application window
window = tk.Tk()
window.title('CCSU Mobile App')
window.geometry("550x650")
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
header_label.place(x=130, y=40)

# Load CSV data using try/except exception handling matching class notes
try:
    calendar_file = "CCSU_Fall_2026_Academic_Calendar.csv"
    data_file = pd.read_csv(calendar_file)
except FileNotFoundError:
    data_file = pd.DataFrame({'CalendarDate': [], 'Buildings': [], 'FacultyName': []})

# Label used to display results with text wrapping
lb = Label(window, justify="left", font=("Arial", 10), bg="white", fg="black", relief="solid", borderwidth=1,
           anchor="nw", padx=10, pady=10, wraplength=450)
lb.place(x=30, y=180, width=490, height=430)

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

# GUI Button Layout Placements for Part 1
button1 = Button(window, text='Calendar', command=calender, bg="light green", activebackground="#98fb98",
                 font=("Arial", 10, "bold"), width=11)
button1.place(x=45, y=120)

button2 = Button(window, text='Buildings', command=building, bg="light green", activebackground="#98fb98",
                 font=("Arial", 10, "bold"), width=11)
button2.place(x=195, y=120)

button3 = Button(window, text='Faculty', command=faculty, bg="light green", activebackground="#98fb98",
                 font=("Arial", 10, "bold"), width=11)
button3.place(x=345, y=120)

# Start the Tkinter main event loop
window.mainloop()