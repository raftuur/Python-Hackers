import socket

HOST = '10.0.0.130'
PORT = 4231

server = socket.socket()

server.blind((HOST, PORT))
print("server")
print("client")

server.listen(1)

client, client_end = server.accept()
print(f"{client_end} connectado no ")

while True:
    command = input('os: ')
    command = command.encode()
    client.send(command)
    print('comando')
    saida = client.recv(1024)
    saida = saida.decode(encoding='iso8859-1')
    print(f"Saida: {saida}")