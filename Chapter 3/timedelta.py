from datetime import date
from datetime import datetime
from datetime import timedelta

#print(timedelta(days=365, hours=5, minutes=1))

now = datetime.now()
# print today's date one year from now
#print("In one year it will be: ", now + timedelta(days=365))

# create a timedelta that uses more than one argument
#print("In two weeks and 3 days it will be: ", now+timedelta(weeks=2,days=3))

# calculate the date 1 week ago, formatted as a string
""" t = datetime.now() - timedelta(weeks=1)
s = t.strftime("%A %B %d, %Y")
print("one week ago it was",s)
 """

### How many days until April Fools' Day?
today = date.today()
afd = date(today.year, 4,1)

if afd < today:
    print(f"April Fool's day already went by {(today-afd).days} days ago")
    afd = afd.replace(year=today.year + 1)  # if so, get the date for next year

# Now calculate the amount of time until April Fool's Day  
time_to_afd = afd - today
print (f"It's just {time_to_afd.days} days until next April Fools' Day!")