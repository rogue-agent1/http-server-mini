#!/usr/bin/env python3
"""Minimal HTTP server from scratch (socket only, no http.server)."""
import sys,socket,os,mimetypes,datetime
def serve(port=8000,root='.'):
    sock=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    sock.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
    sock.bind(('',port)); sock.listen(5)
    print(f"Serving {os.path.abspath(root)} on :{port}")
    try:
        while True:
            conn,addr=sock.accept()
            data=conn.recv(4096).decode('utf-8','ignore')
            if not data: conn.close(); continue
            line=data.split('\r\n')[0]; parts=line.split(' ')
            method,path=parts[0],parts[1] if len(parts)>1 else '/'
            path=path.split('?')[0]
            if path=='/': path='/index.html'
            fpath=os.path.join(root,path.lstrip('/'))
            now=datetime.datetime.utcnow().strftime('%d/%b/%Y %H:%M:%S')
            if os.path.isfile(fpath):
                with open(fpath,'rb') as f: body=f.read()
                ct=mimetypes.guess_type(fpath)[0] or 'application/octet-stream'
                resp=f"HTTP/1.1 200 OK\r\nContent-Type: {ct}\r\nContent-Length: {len(body)}\r\n\r\n".encode()+body
                print(f"[{now}] {addr[0]} {method} {path} 200")
            else:
                body=b"404 Not Found"
                resp=f"HTTP/1.1 404 Not Found\r\nContent-Length: {len(body)}\r\n\r\n".encode()+body
                print(f"[{now}] {addr[0]} {method} {path} 404")
            conn.sendall(resp); conn.close()
    except KeyboardInterrupt: pass
    finally: sock.close()
def main():
    port=int(sys.argv[1]) if len(sys.argv)>1 else 8000
    root=sys.argv[2] if len(sys.argv)>2 else '.'
    serve(port,root)
if __name__=="__main__": main()
