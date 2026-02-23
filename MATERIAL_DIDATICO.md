# Sockets TCP e UDP - Material Didático

## Programação Distribuída e Paralela - CESUPA 2026

---

## 1. Introdução: O que são Sockets?

Um **socket** é um ponto de comunicação entre dois processos, que podem estar na mesma máquina ou em máquinas diferentes conectadas por uma rede. Ele é a interface entre a **camada de aplicação** e a **camada de transporte** no modelo TCP/IP.

### Analogia simples

Pense em um socket como um **telefone**:
- O **endereço IP** é o número do telefone (identifica a máquina).
- A **porta** é o ramal (identifica o processo/aplicação).
- O **socket** é o aparelho telefônico em si (o meio de comunicação).

### Modelo Cliente-Servidor

Na comunicação via sockets, geralmente temos dois papéis:

```
┌──────────┐                      ┌──────────┐
│          │   requisição (req)   │          │
│ CLIENTE  │ ──────────────────►  │ SERVIDOR │
│          │                      │          │
│          │  ◄──────────────────  │          │
│          │   resposta (res)     │          │
└──────────┘                      └──────────┘
```

- **Servidor**: fica "ouvindo" em uma porta, esperando conexões.
- **Cliente**: inicia a comunicação, conectando-se ao servidor.

---

## 2. TCP vs UDP: Diferenças Fundamentais

### TCP (Transmission Control Protocol)

| Característica        | Descrição                                      |
|-----------------------|------------------------------------------------|
| **Conexão**           | Orientado a conexão (handshake de 3 vias)      |
| **Confiabilidade**    | Garante entrega e ordem dos pacotes            |
| **Controle de fluxo** | Sim                                            |
| **Overhead**          | Maior (cabeçalho de 20-60 bytes)               |
| **Uso típico**        | HTTP, FTP, SSH, email, transferência de arquivos|

#### Handshake de 3 vias (Three-Way Handshake)

```
Cliente                          Servidor
   │                                │
   │ ──── SYN ──────────────────►   │   (1) Cliente solicita conexão
   │                                │
   │ ◄──── SYN + ACK ───────────   │   (2) Servidor aceita e confirma
   │                                │
   │ ──── ACK ──────────────────►   │   (3) Cliente confirma
   │                                │
   │     Conexão estabelecida!      │
   │                                │
```

### UDP (User Datagram Protocol)

| Característica        | Descrição                                      |
|-----------------------|------------------------------------------------|
| **Conexão**           | Sem conexão (connectionless)                   |
| **Confiabilidade**    | NÃO garante entrega nem ordem                  |
| **Controle de fluxo** | Não                                            |
| **Overhead**          | Menor (cabeçalho de 8 bytes)                   |
| **Uso típico**        | DNS, streaming de vídeo, jogos online, VoIP    |

### Comparação Visual

```
TCP (como carta registrada):          UDP (como cartão postal):
┌─────────────────────┐               ┌─────────────────────┐
│ ✓ Entrega garantida │               │ ✗ Pode se perder    │
│ ✓ Ordem mantida     │               │ ✗ Pode chegar fora  │
│ ✓ Verificação       │               │   de ordem          │
│ ✗ Mais lento        │               │ ✓ Mais rápido       │
│ ✗ Mais overhead     │               │ ✓ Menos overhead    │
└─────────────────────┘               └─────────────────────┘
```

---

## 3. Fluxo de Comunicação

### Fluxo TCP

```
     SERVIDOR                              CLIENTE
  ┌────────────┐                       ┌────────────┐
  │  socket()  │                       │  socket()  │
  └─────┬──────┘                       └─────┬──────┘
        │                                    │
  ┌─────▼──────┐                             │
  │   bind()   │                             │
  └─────┬──────┘                             │
        │                                    │
  ┌─────▼──────┐                             │
  │  listen()  │                             │
  └─────┬──────┘                             │
        │                                    │
  ┌─────▼──────┐                       ┌─────▼──────┐
  │  accept()  │ ◄──── conexão ──────  │ connect()  │
  └─────┬──────┘                       └─────┬──────┘
        │                                    │
  ┌─────▼──────┐                       ┌─────▼──────┐
  │   recv()   │ ◄──── dados ────────  │   send()   │
  └─────┬──────┘                       └─────┬──────┘
        │                                    │
  ┌─────▼──────┐                       ┌─────▼──────┐
  │   send()   │ ────── dados ──────►  │   recv()   │
  └─────┬──────┘                       └─────┬──────┘
        │                                    │
  ┌─────▼──────┐                       ┌─────▼──────┐
  │  close()   │                       │  close()   │
  └────────────┘                       └────────────┘
```

### Fluxo UDP

```
     SERVIDOR                              CLIENTE
  ┌────────────┐                       ┌────────────┐
  │  socket()  │                       │  socket()  │
  └─────┬──────┘                       └─────┬──────┘
        │                                    │
  ┌─────▼──────┐                             │
  │   bind()   │                             │
  └─────┬──────┘                             │
        │                                    │
  ┌─────▼──────────┐                   ┌─────▼──────────┐
  │  recvfrom()    │ ◄── dados ──────  │   sendto()     │
  └─────┬──────────┘                   └─────┬──────────┘
        │                                    │
  ┌─────▼──────────┐                   ┌─────▼──────────┐
  │   sendto()     │ ──── dados ────►  │  recvfrom()    │
  └─────┬──────────┘                   └─────┬──────────┘
        │                                    │
  ┌─────▼──────┐                       ┌─────▼──────┐
  │  close()   │                       │  close()   │
  └────────────┘                       └────────────┘
```

**Observe**: No UDP, não há `listen()`, `accept()` nem `connect()`, pois não existe conexão!

---

## 4. Exemplos Práticos

### Estrutura dos Exemplos

```
sockets/
├── 01-tcp-python/          # TCP básico em Python
│   ├── servidor_tcp.py
│   └── cliente_tcp.py
├── 02-udp-python/          # UDP básico em Python
│   ├── servidor_udp.py
│   └── cliente_udp.py
├── 03-tcp-java/            # TCP básico em Java
│   ├── ServidorTCP.java
│   └── ClienteTCP.java
├── 04-udp-java/            # UDP básico em Java
│   ├── ServidorUDP.java
│   └── ClienteUDP.java
├── 05-chat-tcp-python/     # Chat multicliente com TCP
│   ├── servidor_chat.py
│   └── cliente_chat.py
└── 06-transferencia-arquivo/ # Transferência de arquivo via TCP
    ├── servidor_arquivo.py
    └── cliente_arquivo.py
```

---

## 5. Como Executar os Exemplos

### Python

Abra **dois terminais**. No primeiro, inicie o servidor:
```bash
python servidor_tcp.py
```

No segundo terminal, execute o cliente:
```bash
python cliente_tcp.py
```

### Java

Compile e execute em dois terminais:
```bash
# Terminal 1 (Servidor)
javac ServidorTCP.java
java ServidorTCP

# Terminal 2 (Cliente)
javac ClienteTCP.java
java ClienteTCP
```

---

## 6. Conceitos Importantes

### Portas

- Portas de **0 a 1023**: portas bem conhecidas (reservadas ao sistema - HTTP=80, HTTPS=443, FTP=21, SSH=22).
- Portas de **1024 a 49151**: portas registradas (usadas por aplicações).
- Portas de **49152 a 65535**: portas dinâmicas/efêmeras.

### Endereços Especiais

| Endereço      | Significado                                    |
|---------------|------------------------------------------------|
| `127.0.0.1`   | Localhost (a própria máquina)                  |
| `0.0.0.0`     | Todas as interfaces de rede                    |
| `localhost`    | Alias para 127.0.0.1                           |

### Codificação de Dados

Em Python 3, sockets trabalham com **bytes**, não strings:
```python
# String para bytes (encode)
mensagem = "Olá".encode('utf-8')

# Bytes para string (decode)
texto = dados.decode('utf-8')
```

### Buffer Size

O `recv()` recebe um parâmetro indicando o tamanho máximo do buffer:
```python
dados = socket.recv(1024)  # Recebe até 1024 bytes
```

---

## 7. Tratamento de Erros Comuns

| Erro                        | Causa                                       | Solução                          |
|-----------------------------|---------------------------------------------|----------------------------------|
| `ConnectionRefusedError`    | Servidor não está rodando                   | Inicie o servidor primeiro       |
| `Address already in use`    | Porta já está em uso                        | Use outra porta ou aguarde       |
| `ConnectionResetError`      | Conexão foi encerrada abruptamente          | Trate com try/except             |
| `TimeoutError`              | Tempo de espera excedido                    | Verifique a rede ou aumente timeout |

### Dica: Reusar Endereço

```python
servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
```
Isso evita o erro "Address already in use" ao reiniciar o servidor rapidamente.

---

## 8. Exercícios Propostos

### Exercício 1 - Calculadora TCP
Crie um servidor TCP que receba expressões matemáticas do cliente (ex: "5 + 3") e retorne o resultado.

### Exercício 2 - Ping-Pong UDP
Crie um cliente e servidor UDP onde o cliente envia "PING" e o servidor responde "PONG". Meça o tempo de ida e volta (RTT).

### Exercício 3 - Servidor de Hora
Crie um servidor UDP que, ao receber qualquer mensagem, retorne a data e hora atual formatada.

### Exercício 4 - Chat Multiusuário
Usando o exemplo 05 como base, adicione as seguintes funcionalidades:
- Mensagens privadas (ex: `/msg usuario mensagem`)
- Lista de usuários online (ex: `/lista`)
- Notificação quando um usuário entra ou sai

### Exercício 5 - Comparação TCP vs UDP
Envie 1000 mensagens usando TCP e UDP. Compare:
- Tempo total de envio
- Número de mensagens recebidas com sucesso
- Documente suas conclusões

---

## 9. Referências

- TANENBAUM, Andrew S. *Redes de Computadores*. 5ª ed. Pearson, 2011.
- KUROSE, James F.; ROSS, Keith W. *Redes de Computadores e a Internet*. 8ª ed. Pearson, 2021.
- Documentação Python - módulo `socket`: https://docs.python.org/3/library/socket.html
- Documentação Java - pacote `java.net`: https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/net/package-summary.html
