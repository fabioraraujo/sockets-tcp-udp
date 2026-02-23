"""
Exemplo 05 - Cliente de Chat TCP
==================================
Este cliente demonstra:
- Uso de THREADS para enviar e receber mensagens simultaneamente
- Thread de recebimento: fica em loop ouvindo mensagens do servidor
- Thread principal: lê do teclado e envia ao servidor

Comandos disponíveis:
  /sair   - Sai do chat
  /online - Lista usuários online

Para testar: execute servidor_chat.py primeiro, depois execute este arquivo
             em múltiplos terminais.
"""

import socket
import threading
import sys

# Configurações
HOST = '127.0.0.1'
PORTA = 5004
BUFFER_SIZE = 1024


def receber_mensagens(cliente_socket):
    """Thread que fica recebendo mensagens do servidor."""
    while True:
        try:
            dados = cliente_socket.recv(BUFFER_SIZE)
            if not dados:
                print("\n[CHAT] Conexão com o servidor perdida.")
                break
            mensagem = dados.decode('utf-8')
            # Limpa a linha atual e imprime a mensagem
            print(f"\r{mensagem}")
            print("Você: ", end='', flush=True)
        except (ConnectionResetError, OSError):
            print("\n[CHAT] Desconectado do servidor.")
            break


def iniciar_cliente():
    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        cliente.connect((HOST, PORTA))
    except ConnectionRefusedError:
        print("[ERRO] Não foi possível conectar ao servidor.")
        print("[DICA] Verifique se o servidor_chat.py está rodando.")
        return

    print(f"[CHAT] Conectado ao servidor {HOST}:{PORTA}")
    print("[CHAT] Comandos: /sair, /online\n")

    # Receber e responder a solicitação de apelido
    prompt = cliente.recv(BUFFER_SIZE).decode('utf-8')
    print(prompt, end='')
    apelido = input()
    cliente.send(apelido.encode('utf-8'))

    # Receber mensagem de boas-vindas
    boas_vindas = cliente.recv(BUFFER_SIZE).decode('utf-8')
    print(boas_vindas)

    # Iniciar thread de recebimento
    thread_receber = threading.Thread(
        target=receber_mensagens,
        args=(cliente,),
        daemon=True
    )
    thread_receber.start()

    # Loop principal: enviar mensagens
    try:
        while True:
            mensagem = input("Você: ")

            if not mensagem:
                continue

            cliente.send(mensagem.encode('utf-8'))

            if mensagem.lower() == '/sair':
                break

    except (KeyboardInterrupt, EOFError):
        print("\n[CHAT] Saindo...")
        try:
            cliente.send("/sair".encode('utf-8'))
        except OSError:
            pass
    finally:
        cliente.close()
        print("[CHAT] Desconectado.")
        sys.exit(0)


if __name__ == '__main__':
    iniciar_cliente()
