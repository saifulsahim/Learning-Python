from datetime import date
from datetime import datetime

#today = date.today()
#print(today)

#print("component:", today.day,today.month, today.year)
#print("Todays weekday : ", today.weekday())


""" days = ["monday","tuesday","wednesday","thursday","friday","saturday","sunday"]
print("Which is a", days[today.weekday()]) """

now = datetime.now()
#print(today) """

t = datetime.time(datetime.now())
#print(t)

#### Date Formatting ####

# %y/%Y - Year, %a/%A - weekday, %b/%B - month, %d - day of month
#print (now.strftime("The current year is: %Y")) # full year with century
#print (now.strftime("Today is %a, %d %B, %y")) # abbreviated day, num, full month, abbreviated year

""" print(now.strftime("Locale date & time : %c"))
print(now.strftime("Locale date : %x"))
print(now.strftime("Locale time : %X")) """

#### Time Formatting ####

# %I/%H - 12/24 Hour, %M - minute, %S - second, %p - locale's AM/PM
print(now.strftime("Current time : %I:%M:%S %p"))
print(now.strftime("Current time : %H:%M"))