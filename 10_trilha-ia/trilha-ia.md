# Trilha IA — AI Platform Engineer

Diário de estudos da trilha **Fase 1: AI Platform Engineer** (17/12/2026 → 09/06/2027) e **Fase 2: AI Engineer + FDE** (10/06/2027 → 22/12/2027).

Ritmo: 2h por dia, 7 dias por semana · Inglês: 30 min por dia.

## Progresso

| Dia | Data | Tema | Status |
|---|---|---|---|
| 01 | 21/12/2026 | Ambiente Python, Git, primeiro script e lab com 3 VMs (KVM + cloud-init) | ✅ |
| 02 | 22/12/2026 | Listas, dicionários, laços e subprocess · preparação dos nós e verificador de pré-requisitos | ✅ |
| 03 | 23/12/2026 | Revisão do check_prep.py e código de saída · cluster kubeadm v1.37 + Calico (1 CP + 2 workers) | ✅ |
| 04 | — | Funções em Python · Pods, Deployments, YAML, escala e rollback | ⏳ |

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

---

## Dia 03 — 23/12/2026

### Parte 1: Revisão do `check_prep.py` (Python mais devagar)

Ajuste de ritmo: o Python do Dia 2 avançou rápido demais. A partir daqui, um conceito por dia, com revisão do código anterior no início de cada aula.

**Leitura bloco por bloco**

| Bloco | O que faz |
|---|---|
| `import subprocess, sys` / `from pathlib import Path` | Traz bibliotecas prontas: rodar comandos Linux, mexer no próprio Python, trabalhar com caminhos |
| `sys.path.insert(0, str(Path(__file__).resolve().parent.parent))` | `__file__` = este arquivo → `.resolve()` = caminho completo → `.parent.parent` = sobe duas pastas → o Python passa a procurar módulos ali |
| `from check_nodes import nodes` | Importa o dicionário de nós do outro arquivo |
| `checks = {...}` | Dicionário: nome do teste → comando Bash. `\"` é uma aspa dentro da string |
| `for nome...` + `for descricao...` | Laço aninhado: cada nó × cada check (3 × 8 = 24 execuções) |
| `sum(1 for s in itens.values() if s == "OK")` | Versão compacta de um contador com `for` + `if` + `ok = ok + 1` |

**Conceito-chave: código de saída**

Comandos como `grep -q`, `test` e `systemctl is-active --quiet` não imprimem nada. O resultado vem pelo **código de saída**: `0` = sucesso, diferente de `0` = falha. No Bash é o `$?`; no Python, `resultado.returncode`.

**Verificação de entendimento**

| Pergunta | Resposta |
|---|---|
| Com 4 nós, quantas execuções? | 32 (4 nós × 8 checks) |
| containerd parado no w1? | `[FALHA] containerd ativo` no bloco do w1; resumo `w1 | OK: 7 | FALHA: 1`; total 23 OK / 1 FALHA |
| Como o script sabe o resultado do `grep -q`? | Pelo código de saída: 0 achou, 1 não achou |

### Parte 2: Cluster Kubernetes com kubeadm

**Decisões do lab**

| Item | Escolha | Motivo |
|---|---|---|
| Versão | v1.37 | A v1.38 saiu em 16/12/2026; instalar a 1.37 permite treinar o **upgrade** com kubeadm (tema da CKA) |
| Rede de pods | `10.244.0.0/16` | O padrão do Calico (`192.168.0.0/16`) conflita com a rede do libvirt (`192.168.122.0/24`) |
| CNI | Calico | Suporta NetworkPolicy (cobrada na CKA) |

#### Passo 1: Instalar kubelet, kubeadm e kubectl nos 3 nós

**Script `lab/install-k8s.sh`**
```bash
#!/bin/bash
set -euo pipefail

cat > /etc/yum.repos.d/kubernetes.repo <<EOF
[kubernetes]
name=Kubernetes
baseurl=https://pkgs.k8s.io/core:/stable:/v1.37/rpm/
enabled=1
gpgcheck=1
gpgkey=https://pkgs.k8s.io/core:/stable:/v1.37/rpm/repodata/repomd.xml.key
exclude=kubelet kubeadm kubectl cri-tools kubernetes-cni
EOF

dnf install -y kubelet kubeadm kubectl --disableexcludes=kubernetes
systemctl enable --now kubelet
echo "== $(hostname): $(kubeadm version -o short) =="
```

| Comando / linha | O que faz |
|---|---|
| `cat > /etc/yum.repos.d/kubernetes.repo` | Cria o repositório oficial do Kubernetes travado na versão 1.37 |
| `gpgcheck=1` + `gpgkey=` | Valida a assinatura dos pacotes |
| `exclude=kubelet kubeadm ...` | Impede que um `dnf update` atualize o Kubernetes sem querer (upgrade é sempre planejado) |
| `dnf install ... --disableexcludes=kubernetes` | Ignora o `exclude` só nesta instalação |
| `systemctl enable --now kubelet` | Liga o kubelet e ativa no boot. Ele fica reiniciando em loop até o `kubeadm init` — **é normal** |
| `kubeadm version -o short` | Mostra a versão instalada |

**Execução nos 3 nós**
```bash
for h in cp1 w1 w2; do ssh marcos@$h 'sudo bash -s' < lab/install-k8s.sh; done
```

#### Passo 2: Inicializar o control plane (só no cp1)

```bash
ssh marcos@cp1
sudo kubeadm init --pod-network-cidr=10.244.0.0/16
```

| Comando | O que faz |
|---|---|
| `kubeadm init` | Gera certificados, sobe etcd, kube-apiserver, scheduler e controller-manager como **static pods** e cria o token de entrada dos workers |
| `--pod-network-cidr=10.244.0.0/16` | Define a faixa de IPs dos pods |

Ao final, o comando imprime um `kubeadm join ...` — guardar para o passo 4.

**Configurar o kubectl**
```bash
mkdir -p ~/.kube
sudo cp /etc/kubernetes/admin.conf ~/.kube/config
sudo chown $(id -u):$(id -g) ~/.kube/config
kubectl get nodes
```

| Comando | O que faz |
|---|---|
| `mkdir -p ~/.kube` | Cria a pasta de configuração do kubectl |
| `cp /etc/kubernetes/admin.conf ~/.kube/config` | Copia o kubeconfig de administrador (endereço do API server + certificado) |
| `chown $(id -u):$(id -g)` | Passa o arquivo para o seu usuário, para usar kubectl sem sudo |
| `kubectl get nodes` | Lista os nós; o cp1 aparece `NotReady` porque ainda falta a rede |

```
NAME   STATUS     ROLES           AGE   VERSION
cp1    NotReady   control-plane   55s   v1.37.4
```

**Onde ficam os componentes do control plane**
```bash
ls /etc/kubernetes/manifests
```
Static pods: o kubelet lê esses YAML e sobe os componentes diretamente, sem depender do API server.

#### Passo 3: Instalar a rede (Calico)

```bash
kubectl apply -f https://docs.tigera.io/calico/latest/manifests/calico.yaml
kubectl get pods -n kube-system -w
kubectl get nodes
```

| Comando | O que faz |
|---|---|
| `kubectl apply -f <url>` | Cria no cluster todos os objetos do manifesto do Calico (DaemonSet, CRDs, RBAC...) |
| `kubectl get pods -n kube-system -w` | Acompanha (`-w` = watch) os pods do sistema até ficarem `Running`; sair com Ctrl+C |
| `kubectl get nodes` | Com o CNI no ar, o cp1 passa a `Ready` |

O Calico detecta sozinho a faixa `10.244.0.0/16` configurada no `kubeadm init`.

#### Passo 4: Juntar os workers

```bash
# no PC (o comando join vem do final do kubeadm init)
for h in w1 w2; do ssh marcos@$h "sudo kubeadm join ..."; done

# se perder o comando, gerar outro no cp1:
kubeadm token create --print-join-command
```

| Comando | O que faz |
|---|---|
| `kubeadm join <ip>:6443 --token ... --discovery-token-ca-cert-hash ...` | Registra o nó no cluster; o hash garante que o worker fala com o control plane certo |
| `kubeadm token create --print-join-command` | Gera um token novo (o original expira em 24h) e imprime o join completo |

#### Passo 5: Validar o cluster

```bash
kubectl get nodes -o wide
kubectl create deployment web --image=nginx --replicas=3
kubectl get pods -o wide
```

| Comando | O que faz |
|---|---|
| `kubectl get nodes -o wide` | Lista os nós com IP, SO, kernel e runtime |
| `kubectl create deployment web --image=nginx --replicas=3` | Cria um Deployment com 3 réplicas do nginx |
| `kubectl get pods -o wide` | Mostra em qual nó e com qual IP cada pod está |

```
NAME   STATUS   ROLES           AGE     VERSION   INTERNAL-IP       OS-IMAGE                            CONTAINER-RUNTIME
cp1    Ready    control-plane   7m34s   v1.37.4   192.168.122.211   AlmaLinux 9.9 (Chartreuse Bobcat)   containerd://2.4.3
w1     Ready    <none>          78s     v1.37.4   192.168.122.2     AlmaLinux 9.9 (Chartreuse Bobcat)   containerd://2.4.3
w2     Ready    <none>          77s     v1.37.4   192.168.122.164   AlmaLinux 9.9 (Chartreuse Bobcat)   containerd://2.4.3
```

**Por que os 3 pods foram todos para o w1?** O Deployment foi criado quando o w2 ainda não estava Ready. O scheduler decide o nó **só quando o pod nasce** e não redistribui pods já rodando.

```bash
kubectl rollout restart deployment web
kubectl get pods -o wide
kubectl get rs
```

| Comando | O que faz |
|---|---|
| `kubectl rollout restart deployment web` | Recria os pods aos poucos (rolling update); o scheduler agora distribui entre w1 e w2 |
| `kubectl get rs` | Lista os ReplicaSets: cada versão do Deployment ganha um novo (base do rollback) |

```
NAME                   READY   STATUS      IP              NODE
web-5fc9f4bf66-mn6ts   0/1     Completed   10.244.190.66   w1
web-664bcc94-65v7l     1/1     Running     10.244.190.68   w1
web-664bcc94-9lzzs     1/1     Running     10.244.80.193   w2
web-664bcc94-hkzb5     1/1     Running     10.244.80.194   w2
```

**O que essa saída mostra**
- **Rolling update:** o pod antigo sai como `Completed` enquanto os novos já estão `Running` — sem derrubar a aplicação.
- **Novo hash no nome** (`5fc9f4bf66` → `664bcc94`): um ReplicaSet novo para a nova versão.
- **IPs por nó:** o Calico reserva um bloco por nó (`10.244.190.x` no w1, `10.244.80.x` no w2).
- `error: deployments.apps "web" already exists` = tentar criar um objeto com nome repetido; inofensivo.

**Bônus: papel dos workers**
```bash
kubectl label node w1 w2 node-role.kubernetes.io/worker=
kubectl get nodes
```
Adiciona o label de papel; a coluna ROLES passa a mostrar `worker` em vez de `<none>`.

**Dica de terminal:** colar `ssh host` + outro comando em duas linhas faz a segunda se perder. Para rodar remoto numa linha só: `ssh marcos@cp1 "comando"`.

### Próximo: Dia 04
- **Python:** funções (devagar, com exercícios curtos).
- **Kubernetes:** Pods e Deployments a fundo, YAML, `kubectl` imperativo com `--dry-run=client -o yaml`, escala e rollback.
