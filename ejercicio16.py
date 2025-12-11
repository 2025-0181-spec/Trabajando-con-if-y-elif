# ejercicio16.py
p=float(input('Precio: '))
if p<50: d=0
elif p<=100: d=0.05
else: d=0.10
print(f'Descuento {d*100}%, Final: {p*(1-d):.2f}')
