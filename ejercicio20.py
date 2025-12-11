# ejercicio20.py
peso=float(input('Peso kg: ')); alt=float(input('Alt m: '))
imc=peso/(alt**2)
if imc<18.5: cat='Bajo peso'
elif imc<25: cat='Normal'
elif imc<30: cat='Sobrepeso'
else: cat='Obesidad'
print(f'IMC {imc:.1f} - {cat}')
