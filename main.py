cont = r = con = co = 0

while True:
    i = int(input('Qual sua idade? '))
    p = ' '
    while p not in 'MF':
        p = str(input('Qual sua pessoa?[M/F]  ')).upper().strip()
    if i > 18:
        cont+=1
    if p == 'M':
        con += 1
    if p == 'F' and i < 20:
        co += 1
    r = ' '
    while r not in 'SN':
        r = str(input('Quer continuar?[S/N]  ')).upper().strip()
    if r == 'N':
        break


print(f'Tem {cont} pessoas maiores de 18 anos')
print(f'Tem {con} hoomens cadastrados')
print(f'Tem {co} mulheres com menos de 20 anos')