"""
Exemplo 01 - Cliente TCP em Python
====================================
Este cliente:
1. Cria um socket TCP
2. Conecta-se ao servidor
3. Envia mensagens digitadas pelo usuário
4. Recebe e exibe as respostas do servidor
5. Encerra quando o usuário digita 'sair'

Para testar: execute servidor_tcp.py primeiro, depois execute este arquivo.
"""

import socket

# Configurações (devem ser iguais às do servidor)
HOST = '127.0.0.1'  # Endereço do servidor
PORTA = 5000         # Porta do servidor
BUFFER_SIZE = 1024   # Tamanho máximo do buffer de recebimento

def iniciar_cliente():
    # 1. Criar o socket TCP
    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        # 2. Conectar ao servidor
        cliente.connect((HOST, PORTA))
        print(f"[CLIENTE] Conectado ao servidor {HOST}:{PORTA}")
        print("[CLIENTE] Digite mensagens (ou 'sair' para encerrar):\n")

        while True:
            # 3. Ler mensagem do usuário
            mensagem = input("Você: ")

            if not mensagem:
                continue

            # 4. Enviar mensagem ao servidor
            cliente.send(mensagem.encode('utf-8'))

            # 5. Receber resposta do servidor
            resposta = cliente.recv(BUFFER_SIZE)
            print(f"Servidor: {resposta.decode('utf-8')}")

            # Verificar se o usuário quer encerrar
            if mensagem.lower() == 'sair':
                break

    except ConnectionRefusedError:
        print("[ERRO] Não foi possível conectar ao servidor.")
        print("[DICA] Verifique se o servidor está rodando.")
    except ConnectionResetError:
        print("[ERRO] Conexão perdida com o servidor.")
    finally:
        # 6. Fechar o socket
        cliente.close()
        print("[CLIENTE] Desconectado.")

if __name__ == '__main__':
    iniciar_cliente()
