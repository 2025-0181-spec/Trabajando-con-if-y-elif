# ejercicio13.py
a=int(input('Año: '))
print('Bisiesto' if (a%400==0) or (a%4==0 and a%100!=0) else 'No bisiesto')
