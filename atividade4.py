tentativas = 0

while True:
    valor = float(input("Digite o valor para saque: R$ "))
    tentativas += 1

    if tentativas == 3:
        print(" Limite de tentativas atingido. Caixa bloqueado.")
        break

    print(f"Saque de R$ {valor:.2f} realizado com sucesso. Tentativa {tentativas}/3.")