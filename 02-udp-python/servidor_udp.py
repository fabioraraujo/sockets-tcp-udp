"""
Exemplo 02 - Servidor UDP em Python
====================================
Este servidor:
1. Cria um socket UDP
2. Faz bind em um endereço e porta
3. Aguarda datagramas dos clientes (recvfrom)
4. Responde com a mensagem em maiúsculas (sendto)

Diferenças em relação ao TCP:
- NÃO há listen() nem accept() (não há conexão)
- Usa recvfrom() em vez de recv() (precisa saber de onde veio)
- Usa sendto() em vez de send() (precisa informar o destino)
- Cada mensagem é independente

Para testar: execute este arquivo primeiro, depois execute cliente_udp.py
"""

import socket

# Configurações do servidor
HOST = '127.0.0.1'
PORTA = 5001         # Porta diferente do exemplo TCP
BUFFER_SIZE = 1024

def iniciar_servidor():
    # 1. Criar o socket UDP
    # AF_INET = IPv4, SOCK_DGRAM = UDP
    servidor = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    # 2. Associar o socket ao endereço e porta
    servidor.bind((HOST, PORTA))
    print(f"[SERVIDOR UDP] Escutando em {HOST}:{PORTA}")
    print("[SERVIDOR UDP] Aguardando datagramas...\n")

    try:
        while True:
            # 3. Receber datagrama (bloqueia até receber)
            # recvfrom retorna os dados E o endereço do remetente
            dados, endereco_cliente = servidor.recvfrom(BUFFER_SIZE)

            mensagem = dados.decode('utf-8')
            print(f"[SERVIDOR] Recebido de {endereco_cliente}: {mensagem}")

            # Verificar se o cliente quer encerrar o servidor
            if mensagem.lower() == 'desligar':
                resposta = "Servidor desligando..."
                servidor.sendto(resposta.encode('utf-8'), endereco_cliente)
                print("[SERVIDOR] Recebido comando de desligar.")
                break

            # 4. Processar e enviar resposta
            # Neste exemplo, convertemos para maiúsculas
            resposta = mensagem.upper()
            servidor.sendto(resposta.encode('utf-8'), endereco_cliente)
            print(f"[SERVIDOR] Enviado para {endereco_cliente}: {resposta}")

    except KeyboardInterrupt:
        print("\n[SERVIDOR] Interrompido pelo usuário.")
    finally:
        servidor.close()
        print("[SERVIDOR] Socket fechado.")

if __name__ == '__main__':
    iniciar_servidor()
