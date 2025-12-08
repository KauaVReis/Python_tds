import os
import time


def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')


SENHA_CORRETA = '123456'
saldo = 0.0
nome = input('Digite o seu nome: ')
limpar_tela()

# Login loop
tentativas = 3
acesso_concedido = False

while tentativas > 0:
    senha = input(f'Olá {nome}. Digite a senha para entrar: ')
    if senha == SENHA_CORRETA:
        acesso_concedido = True
        limpar_tela()
        print(f'Bem-vindo(a), {nome}!')
        break
    else:
        tentativas -= 1
        limpar_tela()
        if tentativas > 0:
            print(
                f'Senha incorreta. Você tem {tentativas} tentativas restantes.')
        else:
            print('Acesso bloqueado. Por favor, dirija-se a um de nossos caixas.')

if acesso_concedido:
    while True:
        print(
            f"\n--- BANCO TDS ---\nCliente: {nome} | Saldo: R$ {saldo:.2f}\n")
        print("1. Depositar")
        print("2. Sacar")
        print("3. Sair")

        opcao = input("\nEscolha uma opção: ")

        if opcao == '1': 
            try:
                valor = float(input("Quanto deseja depositar? R$ "))
                if valor > 0:
                    senha_confirm = input(
                        "Confirme sua senha para depositar: ")
                    if senha_confirm == SENHA_CORRETA:
                        saldo += valor
                        limpar_tela()
                        print(
                            f"Sucesso! Depósito de R$ {valor:.2f} realizado.")
                    else:
                        limpar_tela()
                        print("Senha incorreta! Operação cancelada.")
                else:
                    limpar_tela()
                    print("Valor inválido.")
            except ValueError:
                limpar_tela()
                print("Por favor, digite um número válido.")

        elif opcao == '2': 
            try:
                valor = float(input("Quanto deseja sacar? R$ "))
                if valor > 0:
                    if valor <= saldo:
                        senha_confirm = input(
                            "Confirme sua senha para sacar: ")
                        if senha_confirm == SENHA_CORRETA:
                            saldo -= valor
                            limpar_tela()
                            print(
                                f"Sucesso! Saque de R$ {valor:.2f} realizado.")
                        else:
                            limpar_tela()
                            print("Senha incorreta! Operação cancelada.")
                    else:
                        limpar_tela()
                        print("Saldo insuficiente.")
                else:
                    limpar_tela()
                    print("Valor inválido.")
            except ValueError:
                limpar_tela()
                print("Por favor, digite um número válido.")

        elif opcao == '3': 
            limpar_tela()
            print(f"Obrigado por usar o Banco TDS, {nome}. Até logo!")
            break

        else:
            limpar_tela()
            print("Opção inválida.")
