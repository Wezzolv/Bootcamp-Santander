# SISTEMA BANCÁRIO

Saldo = 200

extrato = [Saldo]


def principal():

    global Saldo

    opcao = int(input('''---------------- MENU ------------------
        
            Escolha uma opção

        [1] Depositar
        [2] Sacar
        [3] Extrato
        [4] Saldo              
            
        [0] Cancelar
        
    ========================================'''))

    if opcao == 1:
        valor = float(input("Digite qual o valor que deseja depositar: "))
        print(("Você acabou de depositar: R$"), valor)

        Saldo = Saldo + valor  # encontrar um jeito de escrever os resultados dentro de extrato

        extrato.append(f"+ R${valor:.2f}")
        principal()

    elif opcao == 2:
        retirar = float(
            input("Digite o valor que deseja sacar:(Limitado a R$500,00 por saque) "))

        if retirar <= 500:

            if Saldo >= retirar:
                print("Sucesso, você acaba de sacar: R$", retirar)

                Saldo = Saldo - retirar

                extrato.append(f"- R${retirar:.2f}")
                principal()

            else:
                "Saldo insuficiente!"
        else:
            print("Você não pode sacar mais de R$500,00")

            principal()

    elif opcao == 3:

        print("Aqui está seu extrato:", extrato)

        principal()

    elif opcao == 4:

        print("Seu saldo atual é: R$", Saldo)

        principal()

    elif opcao == 0:
        print("Obrigado por utilizar nossos serviços, até breve! :) ")

    else:
        print("Digite uma opção válida.")


principal()
