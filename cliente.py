import socket

TCP_PORT = 5000

UDP_PORT = 6000

TCP_HOST = "10.24.1.56"
UDP_HOST = "10.24.1.56"

def cliente_tcp():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((TCP_HOST, TCP_PORT))
    print("[TCP] Conectado")

    while True:
        cmd = input("TCP> ")

        if cmd.lower() == "sair":
            break

        sock.sendall(cmd.encode())
        resposta = sock.recv(4096)
        print(resposta.decode(errors="ignore"))

    sock.close()


def cliente_udp():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    while True:
        cmd = input("UDP> ")

        if cmd.lower() == "sair":
            break

        sock.sendto(cmd.encode(), (UDP_HOST, UDP_PORT))
        sock.settimeout(2)

        try:
            dados, _ = sock.recvfrom(1024)
            print(dados.decode())
        except socket.timeout:
            print("Sem resposta")

    sock.close()


if __name__ == "__main__":
    modo = input("Escolha modo (tcp/udp): ")

    if modo == "tcp":
        cliente_tcp()
    else:
        cliente_udp()
