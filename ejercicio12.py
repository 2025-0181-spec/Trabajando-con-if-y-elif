# ejercicio12.py
a=float(input('a: ')); b=float(input('b: ')); c=float(input('c: '))
pos=sum(x>0 for x in (a,b,c))
neg=sum(x<0 for x in (a,b,c))
zer=sum(x==0 for x in (a,b,c))
if zer>0: print('Hay ceros')
elif pos==3: print('Todos positivos')
elif neg==3: print('Todos negativos')
else: print('Mixtos')
