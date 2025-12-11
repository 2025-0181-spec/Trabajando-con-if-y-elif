# ejercicio07.py
n = int(input('Numero 1-7: '))
dias=['Lunes','Martes','Miercoles','Jueves','Viernes','Sabado','Domingo']
print(dias[n-1] if 1<=n<=7 else 'Fuera de rango')
