import random
while True:
    caracteres = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
    q1 = int(input('Você quer que seu comprimento da senha seja de quantos caracteres?'))

    for i in range(q1):
        print(random.choice(caracteres))
    q2 = input('Gostaria de gerar uma nova senha? [Y/N]')
    if q2 == 'Y':
        print('Continuando')
    elif q2 == "N":
        print('Parando...')
        break
