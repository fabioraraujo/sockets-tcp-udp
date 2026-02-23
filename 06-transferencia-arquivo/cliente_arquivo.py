"""
Exemplo 06 - Cliente de Transferência de Arquivos via TCP
==========================================================
Este cliente demonstra:
- Envio de arquivos via socket TCP
- Leitura de arquivo em modo binário
- Envio de metadados antes dos dados

Protocolo de comunicação:
1. Cliente envia: "NOME_ARQUIVO|TAMANHO_BYTES"
2. Servidor responde: "PRONTO"
3. Cliente envia os bytes do arquivo
4. Servidor confirma: "RECEBIDO"

Para testar:
1. Execute servidor_arquivo.py primeiro
2. Crie um arquivo de teste: echo "Hello World" > teste.txt
3. Execute: python cliente_arquivo.py teste.txt
"""

import socket
import os
import sys

HOST = '127.0.0.1'
PORTA = 5005
BUFFER_SIZE = 4096


def enviar_arquivo(caminho_arquivo):
    # Verificar se o arquivo existe
    if not os.path.exists(caminho_arquivo):
        print(f"[ERRO] Arquivo não encontrado: {caminho_arquivo}")
        return

    nome_arquivo = os.path.basename(caminho_arquivo)
    tamanho = os.path.getsize(caminho_arquivo)

    print(f"[CLIENTE] Arquivo: {nome_arquivo}")
    print(f"[CLIENTE] Tamanho: {tamanho} bytes")

    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        cliente.connect((HOST, PORTA))
        print(f"[CLIENTE] Conectado ao servidor {HOST}:{PORTA}")

        # 1. Enviar metadados
        metadados = f"{nome_arquivo}|{tamanho}"
        cliente.send(metadados.encode('utf-8'))

        # 2. Aguardar confirmação
        resposta = cliente.recv(BUFFER_SIZE).decode('utf-8')
        if resposta != "PRONTO":
            print(f"[ERRO] Servidor não está pronto: {resposta}")
            return

        # 3. Enviar o arquivo
        print("[CLIENTE] Enviando arquivo...")
        bytes_enviados = 0

        with open(caminho_arquivo, 'rb') as arquivo:
            while True:
                dados = arquivo.read(BUFFER_SIZE)
                if not dados:
                    break
                cliente.send(dados)
                bytes_enviados += len(dados)

                progresso = (bytes_enviados / tamanho) * 100
                print(f"\r[CLIENTE] Progresso: {progresso:.1f}%", end='')

        print()  # Nova linha após o progresso

        # 4. Aguardar confirmação de recebimento
        confirmacao = cliente.recv(BUFFER_SIZE).decode('utf-8')
        if confirmacao == "RECEBIDO":
            print("[CLIENTE] Arquivo enviado com sucesso!")
        else:
            print(f"[CLIENTE] Erro no envio: {confirmacao}")

    except ConnectionRefusedError:
        print("[ERRO] Não foi possível conectar ao servidor.")
        print("[DICA] Verifique se o servidor_arquivo.py está rodando.")
    finally:
        cliente.close()


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Uso: python cliente_arquivo.py <caminho_do_arquivo>")
        print("Exemplo: python cliente_arquivo.py teste.txt")
        sys.exit(1)

    enviar_arquivo(sys.argv[1])
