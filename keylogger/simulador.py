from pathlib import Path
from datetime import datetime

ARQUIVO_LOG = Path(__file__).parent / "registro_teclas.txt"

print("Simulador didático de registro de texto.")
print("Digite frases abaixo. O conteúdo digitado aqui será registrado.")
print("Digite 'sair' para encerrar.\n")

while True:
    texto = input("> ")
    if texto.strip().lower() == "sair":
        break

    with ARQUIVO_LOG.open("a", encoding="utf-8") as arquivo:
        horario = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        arquivo.write(f"[{horario}] {texto}\n")

print(f"Registro salvo em: {ARQUIVO_LOG}")
