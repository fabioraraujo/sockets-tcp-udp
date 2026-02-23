"""
Exemplo 02 - Cliente UDP em Python
====================================
Este cliente:
1. Cria um socket UDP
2. Envia datagramas ao servidor (sendto)
3. Recebe respostas (recvfrom)

Diferenças em relação ao TCP:
- NÃO há connect() (não há conexão)
- Usa sendto() em vez de send()
- Usa recvfrom() em vez de recv()
- Não há garantia de entrega!

Para testar: execute servidor_udp.py primeiro, depois execute este arquivo.
"""

import socket

# Configurações
HOST = '127.0.0.1'
PORTA = 5001
BUFFER_SIZE = 1024

def iniciar_cliente():
    # 1. Criar o socket UDP
    cliente = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    # Definir timeout de 3 segundos para não ficar esperando para sempre
    cliente.settimeout(3.0)

    endereco_servidor = (HOST, PORTA)
    print(f"[CLIENTE UDP] Enviando para {HOST}:{PORTA}")
    print("[CLIENTE UDP] Digite mensagens (ou 'sair' para encerrar):\n")

    try:
        while True:
            mensagem = input("Você: ")

            if not mensagem:
                continue

            if mensagem.lower() == 'sair':
                print("[CLIENTE] Encerrando.")
                break

            # 2. Enviar datagrama ao servidor
            cliente.sendto(mensagem.encode('utf-8'), endereco_servidor)

            try:
                # 3. Receber resposta
                dados, endereco = cliente.recvfrom(BUFFER_SIZE)
                print(f"Servidor: {dados.decode('utf-8')}")
            except socket.timeout:
                print("[AVISO] Sem resposta do servidor (timeout de 3s).")
                print("[DICA]  No UDP, pacotes podem se perder!")

    except KeyboardInterrupt:
        print("\n[CLIENTE] Interrompido pelo usuário.")
    finally:
        cliente.close()
        print("[CLIENTE] Socket fechado.")

if __name__ == '__main__':
    iniciar_cliente()
