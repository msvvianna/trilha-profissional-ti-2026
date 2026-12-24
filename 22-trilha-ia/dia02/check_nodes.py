
import subprocess

nodes = {
    "cp1": "control-plane",
    "w1": "worker",
    "w2": "worker",
}

falhas = []
inventario = {}

for nome, papel in nodes.items():

    # Coleta uptime
    resultado = subprocess.run(
        ["ssh", "-o", "ConnectTimeout=3", f"marcos@{nome}", "uptime -p"],
        capture_output=True, text=True,
    )

    if resultado.returncode == 0:
        uptime = resultado.stdout.strip()
        print(f"[OK] {nome:4} ({papel}): {uptime}")

        # Coleta RAM total
        ram = subprocess.run(
            ["ssh", "-o", "ConnectTimeout=3", f"marcos@{nome}",
             "free -g | awk '/Mem:/ {print $2}'"],
            capture_output=True, text=True,
        )

        if ram.returncode == 0:
            ram_gb = int(ram.stdout.strip())

            # Armazena no dicionário de dicionários
            inventario[nome] = {
                "papel": papel,
                "ram_gb": ram_gb
            }
        else:
            print(f"[FALHA RAM] {nome}")
            falhas.append(nome)

    else:
        print(f"[FALHA] {nome:4} ({papel})")
        falhas.append(nome)


# Resumo
print(f"\nTotal: {len(nodes)} nós | Falhas: {falhas}")

# Imprime tabela do inventário
print("\n{:<10} {:<20} {:>10}".format("NÓ", "PAPEL", "RAM (GB)"))
print("-" * 42)

for nome, dados in inventario.items():
    print("{:<10} {:<20} {:>10}".format(
        nome,
        dados["papel"],
        dados["ram_gb"]
    ))

