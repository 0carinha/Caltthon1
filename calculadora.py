while True:
    try:
        num1 = float(input("Digite o primeiro número: "))
        operacao = input("Digite a operação (+, -, *, /): ")
        num2 = float(input("Digite o segundo número: "))

        if(operacao == "+"):
            print(num1 + num2)
        elif(operacao == "-"):
            print(num1 - num2)
        elif(operacao == "*"):
            print(num1 * num2)
        elif(operacao == "/"):
            if(num2 == 0):
                print("Não é possível dividir por zero, digite outro número")
                continue
            else:
                print(num1 / num2)
        else:
            print("Você não digitou alguma operação válida!!!")
            continue
    except ValueError:
        print("Para realizar a conta, você deve digitar um número!")
        continue

    continuar = input("Deseja fazer outra conta? (s/n): ")
    if continuar.lower() != "s":
        print("Até mais!")
        break
