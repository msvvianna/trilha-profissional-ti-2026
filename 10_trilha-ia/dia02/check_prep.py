
import subprocess
import sys
from pathlib import Path

# Permite importar o check_nodes.py que está na pasta pai
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from check_nodes import nodes

usuario = "marcos"


checks = {
    "containerd ativo": "systemctl is-active --quiet containerd",

    "SystemdCgroup": (
        "grep -Eq '^[[:space:]]*SystemdCgroup"
        "[[:space:]]*=[[:space:]]*true' "
        "/etc/containerd/config.toml"
    ),

    "Swap desabilitado": "test -z \"$(swapon --noheadings)\"",

    "Modulo overlay": "lsmod | grep -q '^overlay '",

    "Modulo br_netfilter": "lsmod | grep -q '^br_netfilter '",

    "IP Forward": "test \"$(sysctl -n net.ipv4.ip_forward)\" = 1",

    "Bridge NF iptables": (
        "test \"$(sysctl -n net.bridge.bridge-nf-call-iptables)\" = 1"
    ),

    "SELinux Permissive": "test \"$(getenforce)\" = Permissive",
}

total_ok = 0
total_falhas = 0
resultados = {}

print("=" * 65)
print("        VERIFICACAO DE PRE-REQUISITOS KUBERNETES")
print("=" * 65)

for nome, papel in nodes.items():

    print(f"\nNO: {nome} ({papel})")
    print("-" * 65)

    resultados[nome] = {}

    for descricao, comando in checks.items():

        resultado = subprocess.run(
            [
                "ssh",
                "-o", "ConnectTimeout=3",
                "-o", "BatchMode=yes",
                f"{usuario}@{nome}",
                comando
            ],
            capture_output=True,
            text=True,
            timeout=10
        )

        if resultado.returncode == 0:
            status = "OK"
            total_ok += 1
        else:
            status = "FALHA"
            total_falhas += 1

        resultados[nome][descricao] = status

        print(f"[{status}] {descricao}")

        # Mostra detalhes quando houver falha
        if status == "FALHA":
            detalhe = resultado.stderr.strip()

            if descricao == "SystemdCgroup":
                detalhe = subprocess.run(
                    [
                        "ssh",
                        "-o", "ConnectTimeout=3",
                        "-o", "BatchMode=yes",
                        f"{usuario}@{nome}",
                        "grep -n SystemdCgroup "
                        "/etc/containerd/config.toml"
                    ],
                    capture_output=True,
                    text=True,
                    timeout=10
                ).stdout.strip()

                print("       Configuração encontrada:", detalhe or "Nenhuma ocorrência")

            elif detalhe:
                print(f"       Detalhe: {detalhe}")


print("\n" + "=" * 65)
print("                    RESUMO FINAL")
print("=" * 65)

for nome, itens in resultados.items():

    ok = sum(1 for status in itens.values() if status == "OK")
    falhas = sum(1 for status in itens.values() if status == "FALHA")

    print(f"{nome:8} | OK: {ok} | FALHA: {falhas}")

print("-" * 65)
print(f"Total de verificações OK:     {total_ok}")
print(f"Total de verificações FALHA:  {total_falhas}")
print(f"Total de verificações:        {total_ok + total_falhas}")
print("=" * 65)

