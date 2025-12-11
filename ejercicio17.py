# ejercicio17.py
a=float(input('a: ')); b=float(input('b: ')); c=float(input('c: '))
if not(a+b>c and a+c>b and b+c>a): print('No es triangulo')
else:
    if a==b==c: print('Equilatero')
    elif a==b or b==c or a==c: print('Isosceles')
    else: print('Escaleno')
