from rich import print
from rich.prompt import FloatPrompt, IntPrompt, Prompt

print("[green]=[/green]"*21)
print("[green]=====Calculadora=====[/green]")
print("[green]=[/green]"*21)

print("="*21)
print("[0]sair\n[1]soma\n[2]subtração\n[3]multiplicação\n[4]divisão")
print("="*21)

while 5:
    o = Prompt.ask("[blue]Digite uma das opções acima:[/blue] ").strip().lower()
    if o == "0" or o == "sair":
        break
    elif o == "1" or o == "soma":
        n1 = FloatPrompt.ask("[cyan]Digite o primeiro número:[/cyan] ")
        n2 = FloatPrompt.ask("[cyan]Digite o segundo número:[/cyan] ")
        r = n1 + n2
        print(f"[white]{r}[/white]")
    elif o == "2" or o == "subtração":
            n1 = FloatPrompt.ask("[cyan]Digite o primeiro número:[/cyan] ")
            n2 = FloatPrompt.ask("[cyan]Digite o segundo número:[/cyan] ")
            r = n1 - n2
            print(f"[white]{r}[/white]")
    elif o == "3" or o == "multiplicação":
            n1 = FloatPrompt.ask("[cyan]Digite o primeiro número:[/cyan] ")
            n2 = FloatPrompt.ask("[cyan]Digite o segundo número:[/cyan] ")
            r = n1 * n2
            print(f"[white]{r}[/white]")
    elif o == "4" or o == "divisão":
            n1 = FloatPrompt.ask("[cyan]Digite o primeiro número:[/cyan] ")
            n2 = FloatPrompt.ask("[cyan]Digite o segundo número:[/cyan] ")
            r = n1 / n2
            print(f"[white]{r}[/white]")
    else:
        print("[red]Valor invalido![/red]")
