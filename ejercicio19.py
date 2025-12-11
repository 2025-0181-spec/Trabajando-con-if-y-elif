# ejercicio19.py
h=int(input('Hora 0-23: '))
if 6<=h<=11: print('Mañana')
elif 12<=h<=17: print('Tarde')
elif 18<=h<=23: print('Noche')
elif 0<=h<=5: print('Madrugada')
else: print('Hora invalida')
