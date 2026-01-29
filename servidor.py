import socket
import threading
import os

TCP_HOST = "0.0.0.0"
TCP_PORT = 5000

UDP_HOST = "0.0.0.0"
UDP_PORT = 6000

PASTA_ARQUIVOS = "arquivos"

clientes_tcp = []


def servidor_tcp():
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    servidor.bind((TCP_HOST, TCP_PORT))
    servidor.listen(5)

    print(f"[TCP] Servidor escutando em {TCP_PORT}")

    while True:
        conn, addr = servidor.accept()
        clientes_tcp.append(addr)
        print(f"[TCP] Cliente conectado: {addr}")

        threading.Thread(target=tratar_cliente_tcp, args=(conn, addr)).start()


def tratar_cliente_tcp(conn, addr):
    try:
        while True:
            dados = conn.recv(1024)
            if not dados:
                break

            comando = dados.decode().strip()

            if comando == "LIST":
                arquivos = os.listdir(PASTA_ARQUIVOS)
                resposta = "\n".join(arquivos) if arquivos else "Nenhum arquivo disponível"
                conn.sendall(resposta.encode())

            elif comando.startswith("GET"):
                _, nome = comando.split(maxsplit=1)
                caminho = os.path.join(PASTA_ARQUIVOS, nome)

                if not os.path.exists(caminho):
                    conn.sendall(b"Arquivo nao encontrado")
                else:
                    with open(caminho, "rb") as f:
                        conn.sendall(f.read())

            else:
                conn.sendall(f"Comando recebido: {comando}".encode())

    finally:
        print(f"[TCP] Cliente desconectado: {addr}")
        conn.close()
        clientes_tcp.remove(addr)


def servidor_udp():
    servidor = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    servidor.bind((UDP_HOST, UDP_PORT))

    print(f"[UDP] Servidor escutando em {UDP_PORT}")

    while True:
        dados, addr = servidor.recvfrom(1024)
        mensagem = dados.decode().strip()

        if mensagem == "PING":
            servidor.sendto(b"PONG", addr)

        elif mensagem == "STATUS":
            resposta = f"Clientes TCP conectados: {len(clientes_tcp)}"
            servidor.sendto(resposta.encode(), addr)

        else:
            servidor.sendto(b"Comando UDP desconhecido", addr)


if __name__ == "__main__":
    os.makedirs(PASTA_ARQUIVOS, exist_ok=True)

    threading.Thread(target=servidor_tcp, daemon=True).start()
    servidor_udp()
