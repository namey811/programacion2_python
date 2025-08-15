a = -1
if a > 0:
    print('La condicion se cumplio')
else:
    print('La condicion NO se cumplio')


b = 0

if b > 0:
    print('Es mayor a cero')
elif b < 0:
    print('Es menor a cero')
else:
    print('Es cero')

user = 'namey811'
access_level = 1

if user == 'admin' or access_level == 1:
    print('USUARIO ADMINISTRADOR')
else:
    print ('USUARIO GENERAL')