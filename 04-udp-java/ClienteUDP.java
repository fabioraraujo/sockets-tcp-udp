/**
 * Exemplo 04 - Cliente UDP em Java
 * ===================================
 * Este cliente:
 * 1. Cria um DatagramSocket
 * 2. Envia datagramas ao servidor
 * 3. Recebe respostas
 *
 * Diferenças em relação ao TCP:
 * - Não há conexão (connect)
 * - Usa DatagramPacket para enviar/receber
 * - Pacotes podem se perder (sem garantia de entrega)
 *
 * Para compilar: javac ClienteUDP.java
 * Para executar: java ClienteUDP
 */

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.net.DatagramPacket;
import java.net.DatagramSocket;
import java.net.InetAddress;
import java.net.SocketTimeoutException;

public class ClienteUDP {

    private static final String HOST = "127.0.0.1";
    private static final int PORTA = 5003;
    private static final int BUFFER_SIZE = 1024;
    private static final int TIMEOUT_MS = 3000; // 3 segundos

    public static void main(String[] args) {
        System.out.println("[CLIENTE UDP] Enviando para " + HOST + ":" + PORTA);
        System.out.println("[CLIENTE UDP] Digite mensagens (ou 'sair' para encerrar):\n");

        try (DatagramSocket socket = new DatagramSocket()) {

            // Definir timeout para não ficar esperando para sempre
            socket.setSoTimeout(TIMEOUT_MS);

            InetAddress enderecoServidor = InetAddress.getByName(HOST);
            BufferedReader teclado = new BufferedReader(
                    new InputStreamReader(System.in));

            while (true) {
                System.out.print("Você: ");
                String mensagem = teclado.readLine();

                if (mensagem == null || mensagem.isEmpty()) {
                    continue;
                }

                if (mensagem.equalsIgnoreCase("sair")) {
                    System.out.println("[CLIENTE] Encerrando.");
                    break;
                }

                // Enviar datagrama
                byte[] bufferEnviar = mensagem.getBytes();
                DatagramPacket pacoteEnviar = new DatagramPacket(
                        bufferEnviar, bufferEnviar.length,
                        enderecoServidor, PORTA);
                socket.send(pacoteEnviar);

                // Receber resposta
                try {
                    byte[] bufferReceber = new byte[BUFFER_SIZE];
                    DatagramPacket pacoteRecebido = new DatagramPacket(
                            bufferReceber, bufferReceber.length);
                    socket.receive(pacoteRecebido);

                    String resposta = new String(
                            pacoteRecebido.getData(), 0, pacoteRecebido.getLength());
                    System.out.println("Servidor: " + resposta);

                } catch (SocketTimeoutException e) {
                    System.out.println("[AVISO] Sem resposta do servidor (timeout).");
                    System.out.println("[DICA]  No UDP, pacotes podem se perder!");
                }
            }

        } catch (IOException e) {
            System.err.println("[ERRO] " + e.getMessage());
        }

        System.out.println("[CLIENTE] Encerrado.");
    }
}
