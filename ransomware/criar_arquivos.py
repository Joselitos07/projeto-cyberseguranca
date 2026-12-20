from pathlib import Path

PASTA_TESTE = Path(__file__).parent / "arquivos_teste"
PASTA_TESTE.mkdir(exist_ok=True)

exemplos = {
    "documento.txt": "Este e um documento ficticio para o teste de ransomware.",
    "anotacoes.txt": "Nenhuma informacao real deve ser usada neste experimento.",
}

for nome, conteudo in exemplos.items():
    (PASTA_TESTE / nome).write_text(conteudo, encoding="utf-8")

print(f"Arquivos de teste criados em: {PASTA_TESTE}")
