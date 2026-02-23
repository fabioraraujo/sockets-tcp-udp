"""
Exemplo 06 - Servidor de Transferência de Arquivos via TCP
===========================================================
Este servidor demonstra:
- Recebimento de arquivos via socket TCP
- Protocolo simples: primeiro recebe o nome e tamanho, depois os dados
- Uso prático de sockets para transferência binária

Protocolo de comunicação:
1. Cliente envia: "NOME_ARQUIVO|TAMANHO_BYTES"
2. Servidor responde: "PRONTO"
3. Cliente envia os bytes do arquivo
4. Servidor confirma: "RECEBIDO"

Para testar: execute este arquivo primeiro, depois execute cliente_arquivo.py
"""

import socket
import os

HOST = '127.0.0.1'
PORTA = 5005
BUFFER_SIZE = 4096  # Buffer maior para transferência de arquivos
PASTA_DESTINO = 'arquivos_recebidos'


def iniciar_servidor():
    # Criar pasta de destino se não existir
    if not os.path.exists(PASTA_DESTINO):
        os.makedirs(PASTA_DESTINO)

    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    servidor.bind((HOST, PORTA))
    servidor.listen(1)

    print(f"[SERVIDOR] Servidor de arquivos rodando em {HOST}:{PORTA}")
    print(f"[SERVIDOR] Arquivos serão salvos em: {PASTA_DESTINO}/")
    print("[SERVIDOR] Aguardando conexão...\n")

    try:
        while True:
            conexao, endereco = servidor.accept()
            print(f"[SERVIDOR] Cliente conectado: {endereco}")

            try:
                # 1. Receber metadados (nome|tamanho)
                metadados = conexao.recv(BUFFER_SIZE).decode('utf-8')
                nome_arquivo, tamanho_str = metadados.split('|')
                tamanho = int(tamanho_str)

                print(f"[SERVIDOR] Recebendo: {nome_arquivo} ({tamanho} bytes)")

                # 2. Confirmar que está pronto
                conexao.send("PRONTO".encode('utf-8'))

                # 3. Receber os dados do arquivo
                caminho = os.path.join(PASTA_DESTINO, nome_arquivo)
                bytes_recebidos = 0

                with open(caminho, 'wb') as arquivo:
                    while bytes_recebidos < tamanho:
                        # Calcular quanto ainda falta receber
                        restante = tamanho - bytes_recebidos
                        tamanho_chunk = min(BUFFER_SIZE, restante)

                        dados = conexao.recv(tamanho_chunk)
                        if not dados:
                            break

                        arquivo.write(dados)
                        bytes_recebidos += len(dados)

                        # Mostrar progresso
                        progresso = (bytes_recebidos / tamanho) * 100
                        print(f"\r[SERVIDOR] Progresso: {progresso:.1f}%", end='')

                print()  # Nova linha após o progresso

                if bytes_recebidos == tamanho:
                    conexao.send("RECEBIDO".encode('utf-8'))
                    print(f"[SERVIDOR] Arquivo salvo: {caminho}")
                else:
                    conexao.send("ERRO".encode('utf-8'))
                    print(f"[SERVIDOR] Erro: recebido {bytes_recebidos}/{tamanho} bytes")

            except (ValueError, ConnectionResetError) as e:
                print(f"[SERVIDOR] Erro: {e}")
            finally:
                conexao.close()
                print("[SERVIDOR] Cliente desconectado.\n")
                print("[SERVIDOR] Aguardando próxima conexão...")

    except KeyboardInterrupt:
        print("\n[SERVIDOR] Encerrando...")
    finally:
        servidor.close()


if __name__ == '__main__':
    iniciar_servidor()
