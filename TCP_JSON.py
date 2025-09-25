#Klasse og object oprettelse
class Person:
    def __init__(self, aId,aName,aSdress,aMobile):
        self.id=aId
        self.name=aName
        self.adress= aSdress
        self.mobile=aMobile

    def toJSONString(self):
        return json.dumps({
            "ID":self.id,
            "NAME":self.name,
            "ADDRESS":self.adress,
            "MOBILE":self.mobile 
            })
        


#TPC Server
from socket import *
import threading
import json
serverport=21
serverSocket= socket(AF_INET, SOCK_STREAM)
serverSocket.bind(('',serverport))
serverSocket.listen(1)
print('The server is ready to recive')


#personer = [Person("1","John","Kalvevej 7","4444")]
personer = [{"id":"1","name": "hey","adr": "vej","mob": "6667"}]

def Service(socket:socket):
    while True:
        message = socket.recv(1024).decode().strip()
        if message== 'exit':
            break
    
        dic = json.loads(message)
        #{"command": "add","id":"2","name": "x","adr": "d","mob": "5"}
         #{"command": "add","id":"3","name": "y","adr": "dgg","mob": "444"}
        #{"command":"read"}
        #{"command":"delete","id":"2"}
        command = dic['command']
        if command =="add":
            p = {"id":dic['id'],"name":dic['name'],"adr":dic['adr'],"mob":dic['mob']}
            personer.append(p)
            respnse = "Done"
        elif command=="read":
            respnse = ""
            for p in personer:
                respnse += f"\nId:{p['id']}\n {p['name']}\n {p['id']}\n {p['mob']}"
                print(respnse)
        elif command=="delete":
            respnse="Person not deletet"
            for p in personer:
                if p["id"]==dic['id']:
                    #personer.pop(int(p["id"]))
                    personer.remove(p)
                    respnse="Person deletet"
                    break


        socket.send(respnse.encode())

    socket.close()
    print(f'Connection closed')





while True:
    connectionSocket, addr = serverSocket.accept()
    print( f'connection establiched with{addr}')
    threading.Thread(target=Service, args=(connectionSocket,)).start()
    #Service(connectionSocket)