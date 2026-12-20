from pathlib import Path
from cryptography.fernet import Fernet

BASE = Path(__file__).parent
PASTA_TESTE = BASE / "arquivos_teste"
CHAVE = BASE / "chave.key"
EXTENSAO = ".locked"

if not PASTA_TESTE.is_dir():
    raise SystemExit("Execute primeiro criar_arquivos.py.")

if CHAVE.exists():
    raise SystemExit("A chave já existe. Descriptografe os arquivos antes de repetir o teste.")

chave = Fernet.generate_key()
CHAVE.write_bytes(chave)
cifra = Fernet(chave)

for arquivo in PASTA_TESTE.iterdir():
    if arquivo.is_file() and not arquivo.name.endswith(EXTENSAO):
        conteudo = arquivo.read_bytes()
        arquivo.with_name(arquivo.name + EXTENSAO).write_bytes(cifra.encrypt(conteudo))
        arquivo.unlink()

mensagem = BASE / "mensagem_resgate.txt"
mensagem.write_text(
    "SIMULACAO EDUCATIVA\n"
    "Os arquivos desta pasta foram criptografados para demonstracao.\n"
    "Execute descriptografar.py para restaurar os arquivos usando chave.key.\n",
    encoding="utf-8",
)
print("Simulação concluída. Arquivos .locked criados na pasta de testes.")
