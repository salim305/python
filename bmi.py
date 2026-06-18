#weight/heightsquared

def  _bmi(weight,height):
    bmi=weight/(height*height)
    return bmi
bmi_results = _bmi(70,1.95)

print(_bmi(70,1.95))


if bmi_results <18.5:
    print('underweight')
elif bmi_results <25:
    print('Normal weight')
elif bmi_results <30:
    print('overweight')
else:
    print('obese')













