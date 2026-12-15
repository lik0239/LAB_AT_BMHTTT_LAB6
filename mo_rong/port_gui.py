from os import getenv
import socket
import tkinter as tk

PORT = int(getenv("LAB6_PORT", "8080"))
PORTS = [80, 443, PORT]


def scan():
    result_box.delete("1.0", tk.END)
    for port in PORTS:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(3)
            try:
                sock.connect(("127.0.0.1", port))
                line = f"127.0.0.1:{port} -> OPEN\n"
            except ConnectionRefusedError:
                line = f"127.0.0.1:{port} -> CLOSED (refused)\n"
            except OSError as err:
                line = f"127.0.0.1:{port} -> UNKNOWN ({type(err).__name__})\n"
            result_box.insert(tk.END, line)


root = tk.Tk()
root.title("Lab 6 - Port Scanner")
btn = tk.Button(root, text="Quet", command=scan)
btn.pack(pady=8)
result_box = tk.Text(root, width=42, height=6)
result_box.pack(padx=10, pady=8)
root.mainloop()
