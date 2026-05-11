import socket
import tkinter as tk
from tkinter import messagebox

# -------------------- Scan Function --------------------

def scan_ports():

    target = ip_entry.get()

    # Check empty fields
    if target == "":
        messagebox.showerror("Error", "Enter Target IP")
        return

    try:
        start_port = int(start_entry.get())
        end_port = int(end_entry.get())

    except:
        messagebox.showerror("Error", "Ports must be numbers")
        return

    # Clear old results
    result_text.delete('1.0', tk.END)

    result_text.insert(tk.END, f"Scanning {target}...\n\n")

    open_ports = []

    for port in range(start_port, end_port + 1):

        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        s.settimeout(0.1)

        result = s.connect_ex((target, port))

        if result == 0:
            result_text.insert(
                tk.END,
                f"Port {port} is OPEN\n"
            )

            open_ports.append(port)

        s.close()

    if len(open_ports) == 0:
        result_text.insert(
            tk.END,
            "No open ports found.\n"
        )

    result_text.insert(
        tk.END,
        "\nScan Completed!"
    )

# -------------------- GUI Window --------------------

root = tk.Tk()

root.title("Simple Port Scanner")
root.geometry("550x500")
root.resizable(False, False)

# -------------------- Title --------------------

title = tk.Label(
    root,
    text="PORT SCANNER",
    font=("Arial", 20, "bold"),
    fg="blue"
)

title.pack(pady=10)

# -------------------- IP Address --------------------

tk.Label(
    root,
    text="Target IP Address"
).pack()

ip_entry = tk.Entry(root, width=30)

ip_entry.pack(pady=5)

ip_entry.insert(0, "127.0.0.1")

# -------------------- Start Port --------------------

tk.Label(
    root,
    text="Start Port"
).pack()

start_entry = tk.Entry(root, width=30)

start_entry.pack(pady=5)

start_entry.insert(0, "1")

# -------------------- End Port --------------------

tk.Label(
    root,
    text="End Port"
).pack()

end_entry = tk.Entry(root, width=30)

end_entry.pack(pady=5)

end_entry.insert(0, "100")

# -------------------- Scan Button --------------------

scan_button = tk.Button(
    root,
    text="SCAN PORTS",
    command=scan_ports,
    bg="green",
    fg="white",
    width=20,
    height=2
)

scan_button.pack(pady=15)

# -------------------- Result Box --------------------

result_text = tk.Text(
    root,
    width=60,
    height=15
)

result_text.pack(pady=10)

# -------------------- Run App --------------------

root.mainloop()