import calendar

year = 2025
month = 10

cal = calendar.TextCalendar(firstweekday=6) 
formatted = cal.formatmonth(year, month, w=4, l=1)
print(formatted)