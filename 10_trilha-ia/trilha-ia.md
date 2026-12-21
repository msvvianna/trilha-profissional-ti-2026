# Trilha IA — AI Platform Engineer

Diário de estudos da trilha **Fase 1: AI Platform Engineer** (17/12/2026 → 09/06/2027) e **Fase 2: AI Engineer + FDE** (10/06/2027 → 22/12/2027).

Ritmo: 2h por dia, 7 dias por semana · Inglês: 30 min por dia.

## Progresso

| Dia | Data | Tema | Status |
|---|---|---|---|
| 01 | 21/12/2026 | Ambiente Python, Git, primeiro script e lab com 3 VMs (KVM + cloud-init) | ✅ |
| 02 | — | Listas, dicionários e laços · preparação dos nós para o kubeadm | ⏳ |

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

### Próximo: Dia 02
- **Python:** listas, dicionários e laços — ler os IPs das VMs e testar a conexão com cada uma.
- **Kubernetes:** preparar os 3 nós para o kubeadm (swap off, módulos do kernel, sysctl, containerd).
