import socket, threading

hostname = socket.gethostname()
address = socket.gethostbyname(hostname)

print("가위바위보 서버")
print(f"서버 아이피 : {address}")

game_start = False
c = 0
cl1data = None
cl2data = None
win = None
conns = []

def client_data_get(conn, clnumber):
    global game_start, cl1data, cl2data
    while True:
        if game_start == True:
            break
        else:
            continue
    data = conn.recv(1024).decode()
    if clnumber == 1:
        cl1data = data
    else:
        cl2data = data

server = socket.socket()

port = 2013

server.bind((address, port))

while True:
    if c == 2:
        game_start = True
        break
    else:
        server.listen(2)
        conn, client_address = server.accept()
        conns.append(conn)
        c += 1
        threading.Thread(target=client_data_get, args=[conn, c]).start()

while True:
    if cl1data != None and cl2data != None:
        break
    else:
        continue

cl1data = int(cl1data)
cl2data = int(cl2data)

if cl1data == 1 and cl2data == 2:
    win = 2
elif cl1data == 1 and cl2data == 3:
    win = 1
elif cl1data == 2 and cl2data == 1:
    win = 1
elif cl1data == 2 and cl2data == 3:
    win = 2
elif cl1data == 3 and cl2data == 1:
    win = 2
elif cl1data == 3 and cl2data == 2:
    win = 1
elif cl1data == 3 and cl2data == 3:
    win = 0
elif cl1data == 1 and cl2data == 1:
    win = 0
elif cl1data == 2 and cl2data == 2:
    win = 0

if win == 1:
    conns[0].send("이겼".encode())
    conns[1].send("졌".encode())
elif win == 2:
    conns[1].send("이겼".encode())
    conns[0].send("졌".encode())
else:
    for conn in conns:
        conn.send("비겼".encode())

for conn in conns:
    conn.close()