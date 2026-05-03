import socket
from datetime import datetime

# host + port na kotorom bydet rabotat nash server
ADDRESS = ('localhost', 8000)

#inicializatsiya soketa (vibiraem semeistvo i tip)
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# nastraivaem soket dlya mgnovennogo perezapyska
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

#ykazivaem tot address kotoriyi bydet slyschat nash soket
# s.bind(('127.0.0.1', 8000))
s.bind(ADDRESS)

#zapysk soketa (nachat proslyschivaniye)
s.listen()
print('waiting for connection...')

#conn - soket togo kto k nam podkluchilsya
#addr - address togo kto k nam podkluchilsya
conn, addr =  s.accept()
print(f'Conecction address: {addr}')

#polychayem tekyschee vremya
now = datetime.now()

#polychayem tekyschee vremya k stroke
now = f'Current datetime is {now}'

#kodiryem stroky v baity i otpravlyaem klientskomy sokety
conn.sendall(now.encode('utf-8'))

#zakryvayem soedineniye s klientom

conn.close()

#zakryvayem soedineniye s soketom (vicluchayem server perestayem slyshat)
s.close()

