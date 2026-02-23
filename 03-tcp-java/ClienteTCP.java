/**
 * Exemplo 03 - Cliente TCP em Java
 * ==================================
 * Este cliente:
 * 1. Conecta-se ao servidor TCP
 * 2. Envia mensagens digitadas pelo usuário
 * 3. Recebe e exibe as respostas do servidor
 * 4. Encerra quando o usuário digita "sair"
 *
 * Para compilar: javac ClienteTCP.java
 * Para executar: java ClienteTCP
 */

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.ConnectException;
import java.net.Socket;

public class ClienteTCP {

    private static final String HOST = "127.0.0.1";
    private static final int PORTA = 5002;

    public static void main(String[] args) {
        System.out.println("[CLIENTE] Conectando ao servidor " + HOST + ":" + PORTA + "...");

        try (Socket socket = new Socket(HOST, PORTA)) {

            System.out.println("[CLIENTE] Conectado!");
            System.out.println("[CLIENTE] Digite mensagens (ou 'sair' para encerrar):\n");

            // Streams de comunicação com o servidor
            BufferedReader entrada = new BufferedReader(
                    new InputStreamReader(socket.getInputStream()));
            PrintWriter saida = new PrintWriter(socket.getOutputStream(), true);

            // Stream para ler do teclado
            BufferedReader teclado = new BufferedReader(
                    new InputStreamReader(System.in));

            String mensagem;

            while (true) {
                System.out.print("Você: ");
                mensagem = teclado.readLine();

                if (mensagem == null || mensagem.isEmpty()) {
                    continue;
                }

                // Enviar mensagem ao servidor
                saida.println(mensagem);

                // Receber resposta
                String resposta = entrada.readLine();
                if (resposta != null) {
                    System.out.println("Servidor: " + resposta);
                }

                if (mensagem.equalsIgnoreCase("sair")) {
                    break;
                }
            }

            System.out.println("[CLIENTE] Desconectado.");

        } catch (ConnectException e) {
            System.err.println("[ERRO] Não foi possível conectar ao servidor.");
            System.err.println("[DICA] Verifique se o servidor está rodando.");
        } catch (IOException e) {
            System.err.println("[ERRO] " + e.getMessage());
        }
    }
}
