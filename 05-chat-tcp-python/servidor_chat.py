"""
Exemplo 05 - Servidor de Chat TCP com Múltiplos Clientes
=========================================================
Este servidor demonstra:
- Uso de THREADS para atender múltiplos clientes simultaneamente
- Broadcast de mensagens para todos os clientes conectados
- Gerenciamento de conexões (entrada/saída de usuários)

Conceitos importantes:
- Cada cliente é atendido em uma thread separada
- Uma lista compartilhada armazena todos os clientes conectados
- O servidor faz broadcast: reenvia a mensagem de um cliente para todos

Para testar: execute este arquivo, depois execute cliente_chat.py em
             múltiplos terminais.
"""

import socket
import threading

# Configurações
HOST = '127.0.0.1'
PORTA = 5004
BUFFER_SIZE = 1024

# Lista de clientes conectados: {socket: apelido}
clientes = {}
# Lock para acesso thread-safe à lista de clientes
lock = threading.Lock()


def broadcast(mensagem, remetente=None):
    """Envia uma mensagem para todos os clientes conectados."""
    with lock:
        for cliente_socket in list(clientes.keys()):
            if cliente_socket != remetente:
                try:
                    cliente_socket.send(mensagem.encode('utf-8'))
                except (BrokenPipeError, ConnectionResetError):
                    remover_cliente(cliente_socket)


def remover_cliente(cliente_socket):
    """Remove um cliente da lista."""
    if cliente_socket in clientes:
        apelido = clientes[cliente_socket]
        del clientes[cliente_socket]
        cliente_socket.close()
        print(f"[SERVIDOR] {apelido} desconectou. "
              f"Clientes online: {len(clientes)}")
        broadcast(f">> {apelido} saiu do chat.")


def atender_cliente(cliente_socket, endereco):
    """Função executada em uma thread para cada cliente."""
    try:
        # Solicitar apelido
        cliente_socket.send("Digite seu apelido: ".encode('utf-8'))
        apelido = cliente_socket.recv(BUFFER_SIZE).decode('utf-8').strip()

        if not apelido:
            apelido = f"Anônimo-{endereco[1]}"

        # Registrar cliente
        with lock:
            clientes[cliente_socket] = apelido

        print(f"[SERVIDOR] {apelido} ({endereco}) entrou. "
              f"Clientes online: {len(clientes)}")

        # Notificar todos
        broadcast(f">> {apelido} entrou no chat!")
        cliente_socket.send(
            f"Bem-vindo ao chat, {apelido}! "
            f"({len(clientes)} usuários online)\n".encode('utf-8'))

        # Loop de mensagens
        while True:
            dados = cliente_socket.recv(BUFFER_SIZE)
            if not dados:
                break

            mensagem = dados.decode('utf-8').strip()

            if mensagem.lower() == '/sair':
                cliente_socket.send("Saindo do chat...".encode('utf-8'))
                break

            if mensagem.lower() == '/online':
                with lock:
                    lista = ", ".join(clientes.values())
                cliente_socket.send(
                    f"Online ({len(clientes)}): {lista}\n".encode('utf-8'))
                continue

            # Broadcast da mensagem
            print(f"[CHAT] {apelido}: {mensagem}")
            broadcast(f"{apelido}: {mensagem}", remetente=cliente_socket)

    except (ConnectionResetError, BrokenPipeError):
        pass
    finally:
        remover_cliente(cliente_socket)


def iniciar_servidor():
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    servidor.bind((HOST, PORTA))
    servidor.listen(5)  # Até 5 conexões pendentes na fila

    print(f"[SERVIDOR CHAT] Rodando em {HOST}:{PORTA}")
    print("[SERVIDOR CHAT] Aguardando clientes...\n")
    print("Comandos dos clientes: /sair, /online\n")

    try:
        while True:
            cliente_socket, endereco = servidor.accept()
            print(f"[SERVIDOR] Nova conexão de {endereco}")

            # Criar uma thread para atender o novo cliente
            thread = threading.Thread(
                target=atender_cliente,
                args=(cliente_socket, endereco),
                daemon=True  # Thread encerra quando o programa principal encerra
            )
            thread.start()

    except KeyboardInterrupt:
        print("\n[SERVIDOR] Encerrando...")
        broadcast(">> Servidor está sendo desligado!")
    finally:
        with lock:
            for cs in list(clientes.keys()):
                cs.close()
        servidor.close()
        print("[SERVIDOR] Encerrado.")


if __name__ == '__main__':
    iniciar_servidor()
