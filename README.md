# Projeto de Cybersegurança: Ransomware e Keylogger Simulados

## Objetivo
Este projeto apresenta demonstrações educativas de dois tipos de ameaça: ransomware e keylogger. Os testes são feitos localmente, com arquivos fictícios e entradas digitadas voluntariamente no próprio programa.

## Requisitos
- Python 3 instalado.
- Biblioteca `cryptography` para o exemplo de ransomware.

Instale a dependência com:

```bash
python -m pip install -r requirements.txt
```

## 1. Ransomware simulado

Entre na pasta `ransomware` e execute:

```bash
python criar_arquivos.py
python criptografar.py
python descriptografar.py
```

O primeiro script cria arquivos fictícios na pasta `ransomware/arquivos_teste`. O segundo gera uma chave local e criptografa somente os arquivos dessa pasta, criando arquivos com a extensão `.locked`. O terceiro usa a mesma chave para recuperar os arquivos.

**Atenção:** a chave `chave.key` é necessária para descriptografar. Não a apague antes de concluir o teste. O programa foi limitado à pasta de testes e não percorre outras pastas do computador.

## 2. Keylogger simulado

Entre na pasta `keylogger` e execute:

```bash
python simulador.py
```

Digite algumas frases no próprio terminal. O programa registra as entradas voluntariamente fornecidas em `registro_teclas.txt`. Para encerrar, digite `sair`.

Esta é uma simulação didática: não captura teclas de outros aplicativos, não fica oculto e não envia informações por e-mail.

## 3. Medidas de prevenção e defesa

- **Antivírus/EDR:** ajudam a identificar arquivos e comportamentos suspeitos.
- **Firewall:** controla conexões de rede e reduz comunicações não autorizadas.
- **Atualizações:** corrigem vulnerabilidades exploradas por atacantes.
- **Backups:** cópias de segurança offline ou protegidas ajudam na recuperação após ransomware.
- **Sandbox:** permite analisar arquivos suspeitos em um ambiente isolado.
- **Conscientização:** desconfiar de anexos, links inesperados e pedidos urgentes de credenciais.
- **Menor privilégio:** utilizar contas sem privilégios administrativos no dia a dia.
- **Autenticação multifator:** dificulta o uso indevido de senhas roubadas.

## Conclusão

Com esta atividade, compreendi que o ransomware tenta impedir o acesso aos dados por meio da criptografia, enquanto o keylogger busca registrar informações digitadas. Também observei que medidas como backups, atualizações, antivírus, firewall e cuidado ao abrir arquivos são importantes para reduzir os riscos.

## Limites do experimento

Os scripts foram preparados exclusivamente para demonstração local. Não há persistência, execução automática, ocultação, captura global de teclado ou transmissão de dados.
