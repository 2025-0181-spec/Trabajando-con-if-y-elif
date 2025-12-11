# ejercicio10.py
ang=float(input('Angulo: '))
if ang<90: print('Agudo')
elif ang==90: print('Recto')
elif ang<180: print('Obtuso')
elif ang==180: print('Llano')
else: print('Fuera de rango')
