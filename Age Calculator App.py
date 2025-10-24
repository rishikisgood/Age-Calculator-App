import tkinter as tk
from datetime import date

def calculate_age():
    try:
        day = int(entry_day.get())
        month = int(entry_month.get())
        year = int(entry_year.get())

        dob = date(year, month, day)
        today = date.today()

        age_years = today.year - dob.year
        age_months = today.month - dob.month
        age_days = today.day - dob.day

        if age_days < 0:
            age_months -= 1
            if dob.month == 1:
                days_in_prev_month = (date(dob.year - 1, 12, 31) - date(dob.year - 1, 12, dob.day)).days + dob.day
            else:
                days_in_prev_month = (date(dob.year, dob.month, 1) - date(dob.year, dob.month - 1, 1)).days
            age_days += days_in_prev_month

        if age_months < 0:
            age_years -= 1
            age_months += 12

        result_label.config(text=f"You are {age_years} years, {age_months} months, and {age_days} days old.")
    except ValueError:
        result_label.config(text="Please enter valid numbers for day, month, and year.")
    except Exception as e:
        result_label.config(text=f"An error occurred: {e}")

app = tk.Tk()
app.title("Age Calculator")
app.geometry("300x200") 

label_day = tk.Label(app, text="Day:")
label_day.pack()
entry_day = tk.Entry(app)
entry_day.pack()

label_month = tk.Label(app, text="Month:")
label_month.pack()
entry_month = tk.Entry(app)
entry_month.pack()

label_year = tk.Label(app, text="Year:")
label_year.pack()
entry_year = tk.Entry(app)
entry_year.pack()

calculate_button = tk.Button(app, text="Calculate Age", command=calculate_age)
calculate_button.pack(pady=10)

result_label = tk.Label(app, text="")
result_label.pack()

app.mainloop()