/**
 * Exemplo 04 - Servidor UDP em Java
 * ====================================
 * Este servidor:
 * 1. Cria um DatagramSocket na porta especificada
 * 2. Aguarda datagramas dos clientes
 * 3. Responde com a mensagem em maiúsculas
 *
 * Diferenças em relação ao TCP:
 * - Usa DatagramSocket em vez de ServerSocket
 * - Usa DatagramPacket para enviar/receber
 * - Não há accept() nem conexão
 *
 * Para compilar: javac ServidorUDP.java
 * Para executar: java ServidorUDP
 */

import java.io.IOException;
import java.net.DatagramPacket;
import java.net.DatagramSocket;
import java.net.InetAddress;

public class ServidorUDP {

    private static final int PORTA = 5003;
    private static final int BUFFER_SIZE = 1024;

    public static void main(String[] args) {
        System.out.println("[SERVIDOR UDP] Iniciando na porta " + PORTA + "...");

        try (DatagramSocket socket = new DatagramSocket(PORTA)) {

            System.out.println("[SERVIDOR UDP] Aguardando datagramas...\n");

            byte[] bufferReceber = new byte[BUFFER_SIZE];

            while (true) {
                // Preparar pacote para receber dados
                DatagramPacket pacoteRecebido = new DatagramPacket(
                        bufferReceber, bufferReceber.length);

                // Receber datagrama (bloqueia até receber)
                socket.receive(pacoteRecebido);

                // Extrair informações do pacote
                String mensagem = new String(
                        pacoteRecebido.getData(), 0, pacoteRecebido.getLength());
                InetAddress enderecoCliente = pacoteRecebido.getAddress();
                int portaCliente = pacoteRecebido.getPort();

                System.out.println("[SERVIDOR] Recebido de "
                        + enderecoCliente + ":" + portaCliente + ": " + mensagem);

                // Verificar comando de desligar
                if (mensagem.equalsIgnoreCase("desligar")) {
                    String resposta = "Servidor desligando...";
                    byte[] bufferEnviar = resposta.getBytes();
                    DatagramPacket pacoteEnviar = new DatagramPacket(
                            bufferEnviar, bufferEnviar.length,
                            enderecoCliente, portaCliente);
                    socket.send(pacoteEnviar);
                    System.out.println("[SERVIDOR] Desligando...");
                    break;
                }

                // Processar: converter para maiúsculas
                String resposta = mensagem.toUpperCase();
                byte[] bufferEnviar = resposta.getBytes();

                // Enviar resposta ao cliente
                DatagramPacket pacoteEnviar = new DatagramPacket(
                        bufferEnviar, bufferEnviar.length,
                        enderecoCliente, portaCliente);
                socket.send(pacoteEnviar);

                System.out.println("[SERVIDOR] Enviado para "
                        + enderecoCliente + ":" + portaCliente + ": " + resposta);
            }

        } catch (IOException e) {
            System.err.println("[ERRO] " + e.getMessage());
        }

        System.out.println("[SERVIDOR] Encerrado.");
    }
}
