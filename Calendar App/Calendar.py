import tkinter as tk
import ttkbootstrap as ttk
from ttkbootstrap import Style
import datetime

### FIX GREY BUTTON CREATE REMINDER ISSUE
### WEEKLY VIEW NEEDS FORMATTING AND TO HAVE TOP RIGHT BUTTONS BE APART OF CALENDAR FRAME


class Day():
    def __init__(self, date):
        self.date = date
        self.name = ""
        self.reminderList = []
        self.button = None
        self.label = None
        self.reminderButton = None

class Month():
    def __init__(self, name, prevSpill, daysIn):
        self.name = name
        self.prevSpill = prevSpill
        self.daysIn = daysIn
        self.reminderList = []
        self.daysList = []
        for i in range(1, daysIn + 1):
            self.daysList.append(Day(i)) 
        

###         (Month-prevSpill-daysIn)
months = {
	1: Month("January", 3, 31),
	2: Month("February", 6, 28),
	3: Month("March", 6, 31),
	4: Month("April", 2, 30),
	5: Month("May", 4, 31),
	6: Month("June", 0, 30),
	7: Month("July", 2, 31),
	8: Month("August", 5, 31),
	9: Month("September", 1, 30),
	10: Month("October", 3, 31),
	11: Month("November", 6, 30),
	12: Month("December", 1, 31),
}

today = datetime.date.today()
currentNumber = today.month
currentMonth = months[currentNumber] 
currentYear = today.year
currentDay = today.day
selectedDay = currentMonth.daysList[currentDay - 1]

class App(ttk.Window):
    def __init__(self):
        super().__init__()
        self.title("Calendar")
        self.geometry("1350x725")
        self.resizable(False, False)
        self.MenuBar = MenuBar(self)
        self.Main = Main(self)

        self.mainloop()


class MenuBar(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bootstyle="primary")
        self.parent = parent
        self.place(relx=0, rely=0, relwidth=0.2, relheight=1)
        self.create_reminderlist(selectedDay)

    def create_reminderlist(self, day=None):
        for widget in self.winfo_children():
            widget.destroy()

        label = ttk.Label(self, text=f"{currentMonth.name} Reminders:", bootstyle="inverse-primary", anchor="center", font=("Segoe UI", 16, "bold"))
        label.pack(side="top", fill="x")
        for day in currentMonth.daysList:
            if day.reminderList:
                dayLabel = ttk.Label(self, text=f"{day.date}:", bootstyle="inverse-primary", font=("Segoe UI", 16))
                dayLabel.pack(side="top", anchor="w", padx=10)
                for item in enumerate(day.reminderList):
                    reminderstr = f"- {item[1]}"
                    dayButton = ttk.Button(self, text=reminderstr, bootstyle="primary", command= lambda d=day, r=item[1]: self.edit_reminder(d, r))
                    dayButton.pack(side="top", anchor="w", padx=10)

    def edit_reminder(self, day, reminder):
        oldReminder = None
        for r in day.reminderList:
            if r == reminder:
                oldReminder = r
                break

        def delete_reminder():
            if oldReminder in day.reminderList:
                day.reminderList.remove(oldReminder)
            self.create_reminderlist(day)
            editreminder.destroy()

        def save_edit():
            if oldReminder in day.reminderList:
                day.reminderList.remove(oldReminder)
            newReminder = editreminderEntry.get()
            if newReminder.strip():
                day.reminderList.append(newReminder)
            self.create_reminderlist(day)
            editreminder.destroy()

        editreminder = ttk.Toplevel(self)
        editreminder.title("Edit or Delete Reminder")
        editreminder.geometry("400x150")

        editreminderLabel = ttk.Label(editreminder, text="Edit or Delete Reminder:")
        editreminderLabel.pack(pady=10) 

        editreminderEntry = ttk.Entry(editreminder)
        editreminderEntry.pack(expand=True, fill="x", padx=10)
        editreminderEntry.insert(0, reminder)

        editreminderButton = ttk.Button(editreminder, text="Save", command=save_edit)
        editreminderButton.pack(side="left", padx=70, pady=10)

        deleteButton = ttk.Button(editreminder, text="Delete", command=delete_reminder)
        deleteButton.pack(side="left", padx=70, pady=10)

#### MAIN = RIGHT 80% OF WINDOW

class Main(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.place(relx=0.2, rely=0, relwidth=0.8, relheight=1)
        self.InfoBar = InfoBar(self)
        self.DayLabels = DayLabels(self)
        self.CalendarFrame = CalendarFrame(self)


class InfoBar(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.place(relx=0, rely=0, relwidth=1, relheight=0.04)
        self.create_infobar()

    def create_infobar(self):
        for widget in self.winfo_children():
            widget.destroy()

        shortmonth = currentMonth.name[:3].upper()
        datelabel = f"{shortmonth}   {currentYear}"

        ###TOP right LABELS
        label = ttk.Label(self, text=datelabel, bootstyle="primary", anchor="center", font=("Segoe UI", 10))
        label.place(relx=0.84, rely=0, relwidth=0.1, relheight=1)

        ### PREV BUTTON
        prevButton = ttk.Button(self,text="<", 
        command=lambda: self.parent.CalendarFrame.change_month("-"),
        bootstyle="outline")
        prevButton.place(relx=0.8, rely=0, relwidth=0.05, relheight=1)

        ### NEXT BUTTON
        nextButton = ttk.Button(self, text=">", 
        command=lambda: self.parent.CalendarFrame.change_month("+"),
        bootstyle="outline")
        nextButton.place(relx=0.93, rely=0, relwidth=0.05, relheight=1)

        ###TOP Left BUTTONS
        button1 = ttk.Button(self, text="Week", bootstyle="outline", command=lambda: self.parent.CalendarFrame.create_week())
        button1.place(relx=0, rely=0, relwidth=0.08, relheight=1)
        button2 = ttk.Button(self, text="Month", bootstyle="outline", command=lambda: self.parent.CalendarFrame.create_calendar())
        button2.place(relx=0.08, rely=0, relwidth=0.08, relheight=1)
        button3 = ttk.Button(self, text="Year", bootstyle="outline")
        button3.place(relx=0.16, rely=0, relwidth=0.08, relheight=1)

class DayLabels(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.place(relx=0, rely=0.04, relwidth=1, relheight=0.04)
        week = ["SUN", "MON", "TUES", "WED", "THUR", "FRI", "SAT"]

        for day in week:
            label = ttk.Label(self, text=day, bootstyle="inverse-primary", anchor="center", font=("Segoe UI", 10, "bold"))
            label.pack(side="left", expand=True, fill="both")

class CalendarFrame(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.place(relx=0, rely=0.08, relwidth=1, relheight=0.92)
        self.rowconfigure((1,2,3,4,5,6), weight=1, uniform='a')
        self.columnconfigure((1,2,3,4,5,6,7), weight=1, uniform='a')
        self.create_calendar()

    def create_reminder(self, day=None):

        def reminderSave():
            reminderStr = reminderEntry.get()
            if reminderStr != "":
                day.reminderList.append(reminderStr)
            self.parent.parent.MenuBar.create_reminderlist(day)
            reminderWindow.destroy()

        reminderWindow = ttk.Toplevel(self)
        reminderWindow.title("Create Reminder/Event")
        reminderWindow.geometry("400x150")

        reminderLabel = ttk.Label(reminderWindow, text="Add your event or reminder:")
        reminderLabel.pack(pady=10)

        reminderEntry = ttk.Entry(reminderWindow)
        reminderEntry.pack(expand=True, fill="x", padx=10)

        saveButton = ttk.Button(reminderWindow, text="Save", command=reminderSave)
        saveButton.pack(padx=75, pady=10)



    def create_calendar(self):
        for widget in self.winfo_children():
            widget.destroy()

        pSpill = currentMonth.prevSpill
        greyButton = "secondary"
        greyLabel = "secondary.inverse.Tlabel"
        whiteButton = "light-outline"
        whiteLabel = "primary"
        gridCount, dayCount, nextDate, prevDate = 1, 1, 1, currentMonth.daysIn - pSpill

        for row in range(1,7):
            for col in range(1,8):
                buttonBootstyle = greyButton
                labelBootstyle = greyLabel 
                global selectedDay
                if pSpill > 0:
                    date = prevDate
                    prevDate += 1
                    pSpill -= 1
                elif dayCount > currentMonth.daysIn:
                    date = nextDate
                    nextDate += 1
                else:
                    buttonBootstyle = whiteButton
                    labelBootstyle = whiteLabel
                    date = dayCount
                    dayCount += 1

                selectedDay = currentMonth.daysList[date - 1]
                selectedDay.button = ttk.Button(self, text="", bootstyle=buttonBootstyle, command=lambda d=selectedDay: self.create_reminder(d))
                selectedDay.button.grid(row=row, column=col, sticky="nsew", ipadx=50, ipady=5)

                label = ttk.Label(self, text=str(date), bootstyle=labelBootstyle, font=("Segoe UI", 12))
                label.grid(row=row, column=col, sticky="ne")

                gridCount += 1

    def change_month(self, direction):
        global currentNumber, currentMonth

        if direction == "+":
            if currentNumber < 12:
                currentNumber += 1
            else:
                currentNumber = 1
        elif direction == "-":
            if currentNumber > 1:
                currentNumber -= 1
            else:
                currentNumber = 12

        currentMonth = months[currentNumber]
        self.create_calendar()
        self.parent.InfoBar.create_infobar()
        self.parent.parent.MenuBar.create_reminderlist()


    def create_week(self):
        for widget in self.winfo_children():
            widget.destroy()
        
        week_frame = ttk.Frame(self)
        week_frame.pack(expand=True, fill="both")

        days = {"Sunday": 0, "Monday": 1, "Tuesday": 2, "Wednesday": 3, "Thursday": 4, "Friday": 5, "Saturday": 6}

        for day, day_index in days.items():
            dayDate = currentDay + (days[day] - days[today.strftime("%A")])
            dayFrame = ttk.Frame(week_frame)
            dayFrame.pack(side="left", expand=True, fill="both")
            dayLabel = ttk.Label(dayFrame, text=dayDate, anchor="n")
            dayLabel.pack(expand=True, fill="both")
            for reminder in currentMonth.reminderList:
                reminderLabel = ttk.Label(dayFrame, text=reminder)
                reminderLabel.pack(expand=True, fill="both")


App()
