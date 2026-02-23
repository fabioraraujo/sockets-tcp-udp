/**
 * Exemplo 03 - Servidor TCP em Java
 * ===================================
 * Este servidor:
 * 1. Cria um ServerSocket na porta especificada
 * 2. Aguarda a conexão de um cliente (accept)
 * 3. Lê mensagens do cliente e responde em eco (echo)
 * 4. Encerra quando o cliente envia "sair"
 *
 * Para compilar: javac ServidorTCP.java
 * Para executar: java ServidorTCP
 */

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.ServerSocket;
import java.net.Socket;

public class ServidorTCP {

    private static final int PORTA = 5002;

    public static void main(String[] args) {
        System.out.println("[SERVIDOR] Iniciando servidor TCP na porta " + PORTA + "...");

        // try-with-resources: fecha automaticamente ao sair do bloco
        try (ServerSocket serverSocket = new ServerSocket(PORTA)) {

            System.out.println("[SERVIDOR] Aguardando conexão do cliente...");

            // Aceitar conexão (bloqueia até um cliente conectar)
            Socket clienteSocket = serverSocket.accept();
            System.out.println("[SERVIDOR] Cliente conectado: "
                    + clienteSocket.getInetAddress() + ":" + clienteSocket.getPort());

            // Criar streams de entrada e saída
            BufferedReader entrada = new BufferedReader(
                    new InputStreamReader(clienteSocket.getInputStream()));
            PrintWriter saida = new PrintWriter(clienteSocket.getOutputStream(), true);

            String mensagem;

            // Loop principal: ler mensagens do cliente
            while ((mensagem = entrada.readLine()) != null) {
                System.out.println("[SERVIDOR] Recebido: " + mensagem);

                if (mensagem.equalsIgnoreCase("sair")) {
                    saida.println("Conexão encerrada. Até logo!");
                    System.out.println("[SERVIDOR] Cliente solicitou encerramento.");
                    break;
                }

                // Responder em eco
                String resposta = "[ECO] " + mensagem;
                saida.println(resposta);
                System.out.println("[SERVIDOR] Enviado: " + resposta);
            }

            // Fechar conexão com o cliente
            clienteSocket.close();
            System.out.println("[SERVIDOR] Servidor encerrado.");

        } catch (IOException e) {
            System.err.println("[ERRO] " + e.getMessage());
        }
    }
}
