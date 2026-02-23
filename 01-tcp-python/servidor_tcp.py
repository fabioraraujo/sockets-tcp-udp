"""
Exemplo 01 - Servidor TCP em Python
====================================
Este servidor:
1. Cria um socket TCP
2. Faz bind em um endereço e porta
3. Escuta por conexões
4. Aceita uma conexão
5. Recebe mensagens do cliente e responde em eco (echo)
6. Encerra quando o cliente envia 'sair'

Para testar: execute este arquivo primeiro, depois execute cliente_tcp.py
"""

import socket

# Configurações do servidor
HOST = '127.0.0.1'  # Endereço localhost (apenas conexões locais)
PORTA = 5000         # Porta onde o servidor vai escutar
BUFFER_SIZE = 1024   # Tamanho máximo do buffer de recebimento

def iniciar_servidor():
    # 1. Criar o socket TCP
    # AF_INET = IPv4, SOCK_STREAM = TCP
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Permitir reutilizar o endereço (evita erro "Address already in use")
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    # 2. Associar o socket ao endereço e porta (bind)
    servidor.bind((HOST, PORTA))

    # 3. Colocar o servidor para escutar conexões
    # O argumento 1 indica o número máximo de conexões pendentes na fila
    servidor.listen(1)
    print(f"[SERVIDOR] Escutando em {HOST}:{PORTA}")
    print("[SERVIDOR] Aguardando conexão do cliente...")

    # 4. Aceitar uma conexão (bloqueia até um cliente conectar)
    conexao, endereco_cliente = servidor.accept()
    print(f"[SERVIDOR] Cliente conectado: {endereco_cliente}")

    try:
        while True:
            # 5. Receber dados do cliente
            dados = conexao.recv(BUFFER_SIZE)

            if not dados:
                # Cliente desconectou
                print("[SERVIDOR] Cliente desconectou.")
                break

            mensagem_recebida = dados.decode('utf-8')
            print(f"[SERVIDOR] Recebido: {mensagem_recebida}")

            # Verificar se o cliente quer encerrar
            if mensagem_recebida.lower() == 'sair':
                resposta = "Conexão encerrada. Até logo!"
                conexao.send(resposta.encode('utf-8'))
                print("[SERVIDOR] Cliente solicitou encerramento.")
                break

            # 6. Enviar resposta (eco)
            resposta = f"[ECO] {mensagem_recebida}"
            conexao.send(resposta.encode('utf-8'))
            print(f"[SERVIDOR] Enviado: {resposta}")

    except ConnectionResetError:
        print("[SERVIDOR] Conexão foi resetada pelo cliente.")
    finally:
        # 7. Fechar a conexão e o socket do servidor
        conexao.close()
        servidor.close()
        print("[SERVIDOR] Servidor encerrado.")

if __name__ == '__main__':
    iniciar_servidor()
