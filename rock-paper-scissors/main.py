import random
from rich import print

print("[cyan]=[/cyan]"*28)
print("[cyan]== Pedra, Papel e Tesoura ==[/cyan]")
print("[cyan]=[/cyan]"*28)
print("")

o = ("pedra", "papel", "tesoura")

while True:
    computador = random.choice(o)
    jogador = input("Escolha entre pedra, papel e tesoura: ").strip().lower()

    print(f"[cyan]Você escolheu:[/cyan] {jogador}")
    print(f"[cyan]O computador esccolheu:[/cyan] {computador}")

    if computador == jogador:
        print("[yelow]Empate![/yelow] ")
    elif (computador == "pedra" and jogador == "tesoura" or computador == "tesoura" and jogador == "papel" or computador == "papel" and jogador == "pedra"):
        print("[red]Você perdeu![/red] ")
    elif (computador == "pedra" and jogador == "papel" or computador == "tesoura" and jogador == "pedra" or computador == "papel" and jogador == "tesoura"):
        print("[blue]Você ganhou![/blue] ")
    print("[0]sair; [qualquer tecla]continuar")
    s = input("Quer continuar? ")
    if s == "0":
        break

