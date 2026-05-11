import socket

target = input("Enter Target IP Address: ")

start_port = int(input("Enter Start Port: "))
end_port = int(input("Enter End Port: "))

print("\nScanning Target:", target)
print("Please wait...\n")

open_ports = []

for port in range(start_port, end_port + 1):

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    s.settimeout(0.1)

    result = s.connect_ex((target, port))

    if result == 0:
        print(f"Port {port} is OPEN")
        open_ports.append(port)

    s.close()

if len(open_ports) == 0:
    print("No open ports found.")

print("\nScan Completed!")