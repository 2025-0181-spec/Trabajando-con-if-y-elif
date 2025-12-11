# ejercicio11.py
salario=float(input('Salario mensual: '))
if salario<10000: tasa=0
elif salario<=30000: tasa=0.10
else: tasa=0.20
print(f'Tasa: {tasa*100}% - Impuesto: {salario*tasa}')
