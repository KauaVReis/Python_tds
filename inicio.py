print("Hello World");
from datetime import datetime

ano_atual = datetime.now().year
clube = "SPFC"
campeonato_mundial = 3
ano_fundacao = 1930
print(f"{clube} possui {campeonato_mundial} titulos mundiais.")
print(f"São {ano_atual-ano_fundacao} anos de existencia")

print("=============================================================")
escola = "Senai"
curso = "Tecnico em Desenvolvimento de Sistema"
uc = "Logica de Programação e Algoritimo"

print(
 f"Escola: {escola}\n"
 f"Cursos: {curso}\n"
 f"Unidade Curriculo: {uc}\n"
)

print(f"Programa de Emprestimos \n Responda: (0-Não 1-Sim)")

nome_negativado = int(input("Possui nome negativado?"))
if nome_negativado == 1: #SIM
    print("Não pode realizar emprestimo")
else:
    carteira_assinada = int(input("Possui Carteira assinada?"))
    if carteira_assinada == 0:
        print("Não pode realizar emprestimo")
    else:
        possui_casa_propria = int(input("Possui casa propria?"))
        if possui_casa_propria == 0:
            print("Não pode realizar emprestimo")
        else:
            print("Conceder emprestimo")