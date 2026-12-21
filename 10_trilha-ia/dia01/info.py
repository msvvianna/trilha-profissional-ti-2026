import platform
import socket
import os


def info_sistema():

    # Nome do host
    host = socket.gethostname()

    # Sistema operacional
    so = platform.freedesktop_os_release()["PRETTY_NAME"]

    # Versão do Python
    py = platform.python_version()

    # Load Average
    load = os.getloadavg()

    # Memória RAM total
    with open("/proc/meminfo", "r") as arquivo:
        for linha in arquivo:
            if linha.startswith("MemTotal:"):
                memoria_kb = int(linha.split()[1])
                memoria_gb = memoria_kb / (1024 ** 2)
                break

    return host, so, py, load, memoria_gb


# Coletando informações
host, so, py, load, memoria_gb = info_sistema()


# Exibindo informações
print(f"Host: {host}")
print(f"SO: {so}")
print(f"Python: {py}")
print(f"Load Average : {load[0]:.2f}")
print(f"Memória Total: {memoria_gb:.2f} GB")

