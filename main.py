pares = 0
impares = 0
total = 0
while True:
    n = int(input('Digite um número( 0 para parar): '))
    if n == 0:
        break
    total += 1
    if n % 2 == 0:
        pares += 1
    else:
        impares += 1
print(f'Total de números digitados: {total}')
print(f'Números pares: {pares}')
print(f'Números ímpares: {impares}')
input('Pressione enter para sair...')