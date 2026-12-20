from pathlib import Path
from cryptography.fernet import Fernet, InvalidToken

BASE = Path(__file__).parent
PASTA_TESTE = BASE / "arquivos_teste"
CHAVE = BASE / "chave.key"
EXTENSAO = ".locked"

if not CHAVE.exists():
    raise SystemExit("Chave não encontrada. Não é possível restaurar os arquivos.")

cifra = Fernet(CHAVE.read_bytes())
restaurados = 0

for arquivo in PASTA_TESTE.glob(f"*{EXTENSAO}"):
    try:
        conteudo = cifra.decrypt(arquivo.read_bytes())
    except InvalidToken:
        print(f"Chave inválida para: {arquivo.name}")
        continue

    nome_original = arquivo.name[:-len(EXTENSAO)]
    (PASTA_TESTE / nome_original).write_bytes(conteudo)
    arquivo.unlink()
    restaurados += 1

print(f"Arquivos restaurados: {restaurados}")
