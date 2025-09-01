while True:
    nome = input("Digite um nome (ou 'sair' para encerrar): ")
    if nome.lower() == "sair":
        break
    print(f"Olá, {nome}!")
    numero = 1

while numero <= 20:
    if numero % 2 != 0:
        numero += 1
        continue
    print(numero)
    numero += 1