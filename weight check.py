def bodymassindex(height,weight):
    return round((weight / weight**2),2)
h=float(input('Enter your height in meters: '))
w=float(input('Enter your weight in kg: '))
print('Wellcome to the BMI calculator')
bmi = bodymassindex(h,w)
print('Your IBM is',bmi)
if bmi<=18.5:
    print('your are underweight')
elif 18.5<bmi<=24.9:
    print('your weight is normal')
elif 25<bmi<=29.29:
    print('you are overweight')
else:
    print('   you are obeser')
                        
