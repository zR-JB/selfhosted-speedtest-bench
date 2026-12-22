import socket,threading
l=socket.create_server(('',5000));l.listen(9)
def lane(s):
    b=bytearray(4<<20)
    try:
        while s.recv_into(b,1<<20): pass
    except OSError: pass
while True: threading.Thread(target=lane,args=(l.accept()[0],),daemon=True).start()
