# Trilha IA — AI Platform Engineer

Diário de estudos da trilha **Fase 1: AI Platform Engineer** (17/12/2026 → 09/06/2027) e **Fase 2: AI Engineer + FDE** (10/06/2027 → 22/12/2027).

Ritmo: 2h por dia, 7 dias por semana · Inglês: 30 min por dia.

## Progresso

| Dia | Data | Tema | Status |
|---|---|---|---|
| 01 | 21/12/2026 | Ambiente Python, Git, primeiro script e lab com 3 VMs (KVM + cloud-init) | ✅ |
| 02 | 22/12/2026 | Listas, dicionários, laços e subprocess · preparação dos nós e verificador de pré-requisitos | ✅ |
| 03 | — | Funções e try/except · kubeadm init, Calico e join dos workers | ⏳ |

---

## Dia 01 — 21/12/2026

### Parte 1: Ambiente Python + Git

**O que aprendi**
- **venv**: ambiente isolado do projeto; os pacotes ficam nele e não no sistema (mesma ideia de um container).
- **Git**: `init`, `add`, `commit`, `log`. O Git procura a pasta `.git` subindo de diretório em diretório, então o repositório fica na raiz do projeto e **não se cria um repositório dentro de outro**.
- **Python**: funções, retorno de múltiplos valores, leitura de arquivo com `with open()`, f-strings e **tuplas** com acesso por índice.

**Preparação do ambiente**
```bash
sudo dnf install -y git python3 python3-pip
git config --global init.defaultBranch main

python3 -m venv .venv
source .venv/bin/activate
echo ".venv/" > .gitignore
```

**Script `dia01/info.py`**
```python
import platform
import socket
import os


def info_sistema():
    host = socket.gethostname()
    so = platform.freedesktop_os_release()["PRETTY_NAME"]
    py = platform.python_version()
    load = os.getloadavg()  # tupla: (1 min, 5 min, 15 min)

    with open("/proc/meminfo", "r") as arquivo:
        for linha in arquivo:
            if linha.startswith("MemTotal:"):
                memoria_kb = int(linha.split()[1])
                memoria_gb = memoria_kb / (1024 ** 2)
                break

    return host, so, py, load, memoria_gb


host, so, py, load, memoria_gb = info_sistema()

print(f"Host: {host}")
print(f"SO: {so}")
print(f"Python: {py}")
print(f"Load Average : {load[0]:.2f} {load[1]:.2f} {load[2]:.2f}")
print(f"Memória Total: {memoria_gb:.2f} GB")
```

**Saída**
```
Host: localhost.localdomain
SO: AlmaLinux 10.3 (Mauve Lion)
Python: 3.12.16
Load Average : 0.29 ...
Memória Total: 62.38 GB
```

**Pontos de atenção**
- `os.getloadavg()` retorna uma **tupla** com 3 valores; `{load:.2f}` gera `TypeError`. Use `load[0]`, `load[1]`, `load[2]`.
- `MemTotal` mostra menos que a RAM física (62,38 GB de 64 GB) porque kernel e firmware reservam uma parte.
- Definir um hostname real: `sudo hostnamectl set-hostname lab-host` (obrigatório em cluster).

### Parte 2: Lab Kubernetes com 3 VMs (KVM + cloud-init)

**O que aprendi**
- Criar VMs a partir de uma **cloud image** (qcow2) com disco "filho" (*backing file*): cada VM só grava as diferenças em relação à imagem base.
- **cloud-init**: cria usuário, chave SSH e hostname no primeiro boot, sem instalação manual.
- Infraestrutura como código desde o primeiro dia: os arquivos do lab ficam versionados no Git.

| VM | Papel | vCPU | RAM | Disco |
|---|---|---|---|---|
| cp1 | Control plane | 2 | 4 GB | 40 GB |
| w1 | Worker | 2 | 4 GB | 40 GB |
| w2 | Worker | 2 | 4 GB | 40 GB |

**Imagem base**
```bash
sudo dnf install -y virt-install qemu-img
sudo systemctl enable --now libvirtd
cd /var/lib/libvirt/images
sudo curl -LO https://repo.almalinux.org/almalinux/9/cloud/x86_64/images/AlmaLinux-9-GenericCloud-latest.x86_64.qcow2
```

**cloud-init (`lab/user-data`)**
```bash
[ -f ~/.ssh/id_ed25519 ] || ssh-keygen -t ed25519 -N "" -f ~/.ssh/id_ed25519
cat > user-data <<EOF
#cloud-config
users:
  - name: marcos
    sudo: ALL=(ALL) NOPASSWD:ALL
    shell: /bin/bash
    ssh_authorized_keys:
      - $(cat ~/.ssh/id_ed25519.pub)
EOF
```

**Criação das VMs**
```bash
for vm in cp1 w1 w2; do
  echo "local-hostname: $vm" > meta-$vm
  sudo qemu-img create -f qcow2 -F qcow2 \
    -b /var/lib/libvirt/images/AlmaLinux-9-GenericCloud-latest.x86_64.qcow2 \
    /var/lib/libvirt/images/$vm.qcow2 40G
  sudo virt-install --name $vm --memory 4096 --vcpus 2 \
    --disk /var/lib/libvirt/images/$vm.qcow2 --import \
    --os-variant almalinux9 --network network=default \
    --cloud-init user-data=user-data,meta-data=meta-$vm \
    --noautoconsole
done
```

**Verificação**
```bash
sudo virsh list
sudo virsh net-dhcp-leases default
for h in cp1 w1 w2; do ssh marcos@$h hostname; done
```

```
 Id   Nome   Estado
-------------------------
 1    cp1    executando
 2    w1     executando
 3    w2     executando
```

---

## Dia 02 — 22/12/2026

### Parte 1: Listas, dicionários, laços e subprocess

**O que aprendi**
- **Lista** `[]`: sequência ordenada, acessada por índice. Ex.: `["cp1", "w1", "w2"]`. Métodos úteis: `.append()`, `len()`.
- **Dicionário** `{}`: pares chave → valor, acessado pela chave. Ex.: `{"cp1": "control-plane"}`.
- **Dicionário de dicionários**: estrutura de inventário, ex.: `{"cp1": {"papel": "control-plane", "ram_gb": 3}}`.
- **for** com `.items()`: percorre chave e valor ao mesmo tempo.
- **subprocess.run()**: executa comandos do Linux a partir do Python.
  - `capture_output=True` captura `stdout` e `stderr`; `text=True` devolve texto em vez de bytes.
  - `returncode == 0` equivale a `$? == 0` no Bash (sucesso).
- **Formatação de colunas** em f-string: `{nome:<10}` (alinha à esquerda), `{valor:>10}` (à direita), `{nome:4}` (largura fixa).

**Inventário dos nós (exercício)**

Coleta uptime e RAM de cada nó via SSH e monta uma tabela.

```python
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


print(f"\nTotal: {len(nodes)} nós | Falhas: {falhas}")

print(f"\n{'NÓ':<10} {'PAPEL':<20} {'RAM (GB)':>10}")
print("-" * 42)

for nome, dados in inventario.items():
    print(f"{nome:<10} {dados['papel']:<20} {dados['ram_gb']:>10}")
```

**Saída**
```
[OK] cp1  (control-plane): up 7 minutes
[OK] w1   (worker): up 7 minutes
[OK] w2   (worker): up 0 minutes

Total: 3 nós | Falhas: []

NÓ         PAPEL                  RAM (GB)
------------------------------------------
cp1        control-plane                 3
w1         worker                        3
w2         worker                        3
```

**Pontos de atenção**
- Duas conexões SSH por nó podem virar uma só: `"uptime -p; free -g | awk ..."` e separar a saída com `.split("\n")`.
- Preferir f-string a `.format()` (padrão atual do Python).
- `free -g` arredonda para baixo: VM de 4 GB mostra 3 GB. O kubeadm exige no mínimo 2 GB.

### Parte 2: Preparação dos nós para o kubeadm

**Por que cada passo**

| Passo | Motivo |
|---|---|
| Swap desligado | O kubelet não aceita swap por padrão: atrapalha o controle de memória dos pods |
| SELinux permissive | Recomendação do kubeadm para lab (em produção: enforcing com políticas) |
| Firewall desligado | Simplifica o lab; em produção, liberar as portas do Kubernetes |
| Módulos `overlay` e `br_netfilter` | `overlay` para as camadas dos containers; `br_netfilter` para o tráfego das bridges passar pelo iptables |
| sysctl `ip_forward` e `bridge-nf-call-iptables` | O nó precisa rotear pacotes entre pods e aplicar regras de iptables nas bridges |
| containerd com `SystemdCgroup = true` | Runtime e kubelet precisam usar o mesmo gerenciador de cgroups (systemd) |

**Script `lab/prep-node.sh`**
```bash
#!/bin/bash
set -euo pipefail

# 1. Swap
swapoff -a
sed -i '/\sswap\s/ s/^/#/' /etc/fstab

# 2. SELinux permissive (lab)
setenforce 0 || true
sed -i 's/^SELINUX=enforcing/SELINUX=permissive/' /etc/selinux/config

# 3. Firewall desligado (lab)
systemctl disable --now firewalld 2>/dev/null || true

# 4. Módulos do kernel
cat > /etc/modules-load.d/k8s.conf <<EOF
overlay
br_netfilter
EOF
modprobe overlay
modprobe br_netfilter

# 5. sysctl
cat > /etc/sysctl.d/k8s.conf <<EOF
net.bridge.bridge-nf-call-iptables  = 1
net.bridge.bridge-nf-call-ip6tables = 1
net.ipv4.ip_forward                 = 1
EOF
sysctl --system > /dev/null

# 6. containerd
dnf install -y dnf-plugins-core
dnf config-manager --add-repo https://download.docker.com/linux/centos/docker-ce.repo
dnf install -y containerd.io
mkdir -p /etc/containerd
containerd config default > /etc/containerd/config.toml
sed -i 's/SystemdCgroup = false/SystemdCgroup = true/' /etc/containerd/config.toml
systemctl enable --now containerd

echo "== $(hostname) pronto =="
```

- `set -euo pipefail`: o script para no primeiro erro, em variável não definida ou em falha dentro de um pipe.
- `|| true`: ignora o erro de comandos que podem falhar sem problema (ex.: firewalld não instalado).

**Execução nos 3 nós de uma vez**
```bash
chmod +x lab/prep-node.sh
for h in cp1 w1 w2; do ssh marcos@$h 'sudo bash -s' < lab/prep-node.sh; done
```
`bash -s` lê o script pela entrada padrão: não é preciso copiar o arquivo para as VMs.

### Parte 3: Verificador automatizado de pré-requisitos

**O que aprendi**
- **Dicionário de checks**: cada verificação é um par descrição → comando, então acrescentar um check novo é só uma linha.
- **Laço aninhado**: para cada nó, executa todos os checks.
- **Módulos e import**: `check_nodes.py` virou um módulo com o inventário (`nodes`), reaproveitado por outros scripts.
  - `if __name__ == "__main__":` faz um bloco rodar só quando o arquivo é executado diretamente, e não quando é importado.
  - `sys.path.insert(...)` com `pathlib.Path` permite importar um arquivo da pasta pai.
- **SSH não interativo**: `BatchMode=yes` falha em vez de pedir senha; `ConnectTimeout` e `timeout` evitam que o script trave.
- **Contagem com gerador**: `sum(1 for s in itens.values() if s == "OK")`.
- **Checks que retornam só o código de saída**: `grep -q`, `test`, `systemctl is-active --quiet` — o Python só olha o `returncode`.

**Módulo de inventário `check_nodes.py`**
```python
nodes = {
    "cp1": "control-plane",
    "w1": "worker",
    "w2": "worker",
}

if __name__ == "__main__":
    # verificações do check_nodes.py
    pass
```

**Script `dia02/check_prep.py`**
```python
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
```

**Saída (resumo)**
```
=================================================================
                    RESUMO FINAL
=================================================================
cp1      | OK: 8 | FALHA: 0
w1       | OK: 8 | FALHA: 0
w2       | OK: 8 | FALHA: 0
-----------------------------------------------------------------
Total de verificações OK:     24
Total de verificações FALHA:  0
Total de verificações:        24
=================================================================
```

**Pontos de atenção**
- O bloco de `ssh` aparece duas vezes: no Dia 3 ele vira uma **função** reutilizável (`executar_remoto(no, comando)`).
- `subprocess.run(..., timeout=10)` lança `TimeoutExpired` se o nó não responder; hoje isso derruba o script. No Dia 3 tratamos com `try/except`.

### Próximo: Dia 03
- **Python:** funções com parâmetros e retorno, `try/except` — refatorar o verificador.
- **Kubernetes:** instalar kubeadm, kubelet e kubectl, `kubeadm init` no cp1, rede com Calico e join de w1 e w2. Cluster no ar.
