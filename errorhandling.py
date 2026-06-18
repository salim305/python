try:
 age = int (input('Enter age:'))
 print(age)
except :
    print('enter a valid number')

try:

        number = int(input('enter a number:'))
        results=10/number
        print(results)
except ValueError:
   print('invalid number entered')
except ZeroDivisionError:
   print('cannot divide by zero')
           