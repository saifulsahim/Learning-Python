try:
    answer = input("What should i divide by 10")
    num = int(answer)
    print(10/num)

except ZeroDivisionError as e: 
    print("You can't divide by zero")
except ValueError as e:
    print("You didn't give a valid number")
    print(e)
finally:
    print("Always runs")