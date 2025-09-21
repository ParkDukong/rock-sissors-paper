import socket

print("가위바위보 클라이언트")

client = socket.socket()

client.connect((input("호스트의 아이피를 입력해주세요. >>"), 2013))

send_data = input("가위, 바위, 보 중 하나를 선택하세요. (가위 : 1, 바위 : 2, 보 : 3) >> ")
client.send(send_data.encode())

get_data = client.recv(1024).decode()

print("경기가 종료되었습니다")
if get_data == "비겼":
    print("경기가 비겼습니다.")
else:
    print(f"당신은 {get_data}습니다.")