import socket 
import threading
import time

open_ports = 0
lock = threading.Lock()

print("=" * 60)
print("    python port scanner     ")
print("=" * 70)

target = input("enter the IP address: ")

print("\n scanning.... \n")
print("{:<10} {:<10} {}".format("port", "status", "service", "banner"))
print("-" * 70)

def get_banner(sock):
   try:
      banner = sock.recv(1024).decode().strip()
      return banner
   except:
    return "no banner"

def scan_port(port):
   global open_ports

   sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
   sock.settimeout(0.1)

   result = sock.connect_ex((target, port))

   if result == 0:
      try:
         service = socket.getservbyport(port)
      except OSError:
         service = "unknown"
      banner = "no banner"

      try:
         sock.send(b"head / http / 1.0\r\n\r\n")
         banner = sock.recv(1024).decode().strip()
         if banner == " ":
            banner = "No banner"
      except:
        banner = "no banner"
        with lock:
           open_ports += 1
      print(f"banner: {banner}")
      print("{:<10} {:<10} {}".format(port, "open", service,banner[:40]))
      sock.close() 

start = time.time()

threads = []
for port in range(1, 1026):
    t=threading.Thread(target=scan_port, args=(port,))
    threads.append(t)
    t.start()
for t in threads:
   t.join()

end = time.time()

print("\n scan completed")
print(f"total open ports:{open_ports}")
print(f"time taken: {end-start:.2f} seconds")