import calendar


""" def count_days(year, month, whichday):
    month_name = calendar.month_name[month]
    day_name = calendar.day_name[whichday]
    day_count = 0


    # মাসের প্রথম দিন কোন weekday আর কত দিন আছে
    first_weekday, num_days = calendar.monthrange(year, month)
    #print(first_weekday) 
   # print(num_days) 

    target_days = (7 - (first_weekday - whichday)) + 1
    count = ((num_days - target_days) // 7) + 1

    # মাসে ওই weekday কয়বার আছে
    #count = (num_days + (first_weekday - whichday) % 7) 
    return (count) """



def count_days(theyear, themonth, whichday):
    daycount = 0
    weekslist = calendar.monthcalendar(theyear,themonth)
    # print(weekslist)
    # exit()
    # monthcalendar returns an array of week lists, like this:
    # [
    # [0,0,1,1,1,1,1]
    # [1,1,1,1,1,1,1]
    # [1,1,1,1,1,1,1]
    # [1,1,1,1,1,1,0]
    # [1,1,1,0,0,0,0]
    # ]
    for week in weekslist:
        if week[whichday] != 0:
            print(week[whichday])
            daycount += 1
    return daycount

print(count_days(2030,1,5))