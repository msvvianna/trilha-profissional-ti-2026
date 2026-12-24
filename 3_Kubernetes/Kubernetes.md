# Kubernetes

## 📅 21/12/2026

### Aula 1 – Introdução sobre o curso

### Aula 2 – Como funciona e por que utilizar o kubernetes?

O **Kubernetes (K8s)** é uma plataforma de código aberto utilizada para **orquestrar, gerenciar e automatizar aplicações executadas em contêineres**, como Docker.

#### 1. Como funciona o Kubernetes?

O Kubernetes organiza os contêineres em um cluster composto por:

- **Control Plane:** responsável por controlar e gerenciar o cluster.
- **Worker Nodes:** servidores que executam as aplicações.
- **Pods:** menor unidade de execução do Kubernetes, onde ficam os contêineres.
- **Deployments:** controlam a quantidade de réplicas e as atualizações das aplicações.
- **Services:** permitem a comunicação e o acesso às aplicações.

O Kubernetes monitora continuamente o ambiente e mantém o estado desejado das aplicações, reiniciando contêineres com falhas ou criando novas réplicas quando necessário.

#### 2. Por que utilizar Kubernetes?

As principais vantagens são:

- **Escalabilidade:** aumenta ou reduz automaticamente a quantidade de réplicas conforme a demanda.
- **Alta disponibilidade:** mantém as aplicações disponíveis mesmo quando ocorre falha em um contêiner ou servidor.
- **Automação:** automatiza implantação, atualização e recuperação de aplicações.
- **Balanceamento de carga:** distribui o tráfego entre as aplicações.
- **Gerenciamento centralizado:** facilita administrar aplicações distribuídas em vários servidores.
- **Portabilidade:** permite executar aplicações em ambientes locais, nuvem ou ambientes híbridos.

#### 3. Exemplo prático

Imagine uma aplicação web que recebe muitos acessos.

Com Kubernetes, é possível configurar três réplicas da aplicação. Se um Pod apresentar falha, o Kubernetes identifica o problema e cria outro para manter a quantidade desejada.

**Resumindo:** Kubernetes é utilizado para automatizar a implantação, o gerenciamento, a escalabilidade e a disponibilidade de aplicações em contêineres, tornando a infraestrutura mais eficiente, resiliente e fácil de administrar.


## 📅 22/12/2026

![Componentes de um cluster Kubernetes](../img/Kubernetes/01.png)

*Componentes de um cluster Kubernetes. Fonte: [documentação oficial do Kubernetes](https://kubernetes.io/docs/concepts/overview/components/).*

Um cluster Kubernetes é dividido em duas partes:

- **Control Plane (plano de controle):** o "cérebro" do cluster. Toma as decisões, guarda o estado e reage a eventos.
- **Data Plane (plano de dados):** os **Nodes** (workers), que executam de fato os Pods das aplicações.

### Aula 3 – Arquitetura do Kubernetes: Control Plane

O Control Plane é responsável por manter o **estado desejado** do cluster: ele compara o que foi declarado (ex.: "quero 3 réplicas") com o que está rodando e age para corrigir as diferenças. Em produção, costuma rodar em 3 ou mais nós para ter alta disponibilidade.

#### kube-apiserver (`api`)

- É a **porta de entrada** do cluster e o único componente que fala diretamente com o etcd.
- Expõe a API REST do Kubernetes: `kubectl`, dashboards, pipelines e os próprios componentes internos se comunicam **sempre** através dele.
- Faz autenticação, autorização (RBAC) e validação das requisições (admission controllers).
- Na figura, é o centro de tudo: todas as setas passam por ele.

#### etcd (`etcd`)

- Banco de dados **chave-valor distribuído** onde fica guardado todo o estado do cluster (Pods, Deployments, Services, Secrets, ConfigMaps etc.).
- É a "fonte da verdade" do cluster: se o etcd for perdido sem backup, a configuração do cluster é perdida.
- Usa o algoritmo de consenso Raft, por isso normalmente roda com número ímpar de membros (3 ou 5).

```bash
# Backup do etcd (exemplo)
ETCDCTL_API=3 etcdctl snapshot save /backup/etcd-snapshot.db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
```

#### kube-scheduler (`sched`)

- Decide **em qual Node** cada Pod novo vai rodar.
- Avalia recursos disponíveis (CPU, memória), `nodeSelector`, afinidade/antiafinidade, taints e tolerations, entre outros.
- Ele apenas escolhe o Node e registra a decisão no API Server; quem cria o contêiner é o kubelet daquele Node.

#### kube-controller-manager (`c-m`)

- Executa os **controllers**: loops de controle que observam o estado atual pelo API Server e agem para chegar ao estado desejado.
- Exemplos de controllers:
  - **Node controller:** detecta quando um Node para de responder.
  - **ReplicaSet/Deployment controller:** garante o número de réplicas declarado.
  - **Job controller:** cria Pods para executar tarefas até concluírem.
  - **EndpointSlice controller:** liga Services aos Pods.
  - **ServiceAccount controller:** cria contas de serviço padrão nos namespaces.

#### cloud-controller-manager (`c-c-m`) – opcional

- Integra o cluster com a **API do provedor de nuvem** (AWS, Azure, GCP, OCI...).
- Cria Load Balancers para Services do tipo `LoadBalancer`, gerencia rotas e verifica se uma VM (Node) ainda existe na nuvem.
- Em clusters on-premises (bare metal), normalmente não existe — por isso aparece como *optional* na figura.

### Aula 4 – Arquitetura do Kubernetes: Data Plane

O Data Plane é formado pelos **Nodes** (worker nodes), as máquinas físicas ou virtuais onde os Pods das aplicações rodam. Cada Node possui os componentes abaixo, que se comunicam com o Control Plane através do API Server.

#### kubelet (`kubelet`)

- Agente que roda em **cada Node**.
- Recebe do API Server as especificações dos Pods (PodSpecs) designados ao seu Node e garante que os contêineres estejam rodando e saudáveis.
- Executa os health checks (liveness, readiness e startup probes) e reporta o status do Node e dos Pods ao API Server.
- Não gerencia contêineres que não foram criados pelo Kubernetes.

#### kube-proxy (`k-proxy`)

- Componente de rede que roda em **cada Node**.
- Implementa o conceito de **Service**: mantém regras de rede (iptables, IPVS ou nftables) para que o tráfego enviado ao IP do Service chegue a um dos Pods correspondentes, fazendo balanceamento de carga.
- Alguns plugins de rede (ex.: Cilium) podem substituir o kube-proxy.

#### Container Runtime

- Não aparece na figura, mas é essencial: é o software que de fato **executa os contêineres** (ex.: containerd, CRI-O).
- O kubelet conversa com ele através da interface **CRI** (Container Runtime Interface).

### Fluxo resumido: criando um Deployment

1. O usuário executa `kubectl apply -f deployment.yaml` → a requisição chega ao **API Server**.
2. O API Server valida e grava o objeto no **etcd**.
3. O **Controller Manager** percebe o novo Deployment e cria o ReplicaSet e os Pods (ainda sem Node).
4. O **Scheduler** escolhe um Node para cada Pod e registra a decisão no API Server.
5. O **kubelet** do Node escolhido vê o Pod atribuído e pede ao **container runtime** para iniciar os contêineres.
6. O **kube-proxy** atualiza as regras de rede para que o Service encaminhe tráfego aos novos Pods.

### Resumo dos componentes

| Componente               | Onde roda     | Função                                                |
|--------------------------|---------------|-------------------------------------------------------|
| kube-apiserver           | Control Plane | Porta de entrada; expõe a API do cluster              |
| etcd                     | Control Plane | Armazena todo o estado do cluster                     |
| kube-scheduler           | Control Plane | Escolhe o Node de cada Pod                            |
| kube-controller-manager  | Control Plane | Executa os controllers (estado atual → desejado)      |
| cloud-controller-manager | Control Plane | Integração com o provedor de nuvem (opcional)         |
| kubelet                  | Cada Node     | Garante que os Pods do Node estejam rodando           |
| kube-proxy               | Cada Node     | Regras de rede e balanceamento dos Services           |
| Container runtime        | Cada Node     | Executa os contêineres (containerd, CRI-O)            |

**Para memorizar:** o Control Plane **decide** (API Server recebe, etcd guarda, Scheduler posiciona, Controller Manager corrige) e o Data Plane **executa** (kubelet roda os Pods, kube-proxy cuida da rede).

## 📅 23/12/2026

### Aula 5 - kind: Criação de um cluster de testes local

**Kind config.yaml:**

**For AMD64 / x86_64**
```bash
[ $(uname -m) = x86_64 ] && curl -Lo ./kind https://kind.sigs.k8s.io/dl/v0.33.0/kind-linux-amd64
chmod +x ./kind
sudo mv ./kind /usr/local/bin/kind
```

```bash
kind: Cluster
apiVersion: kind.x-k8s.io/v1alpha4
nodes:
- role: control-plane
  kubeadmConfigPatches:
  - |
    kind: InitConfiguration
    nodeRegistration:
      kubeletExtraArgs:
        node-labels: "ingress-ready=true"
  extraPortMappings:
  - containerPort: 80
    hostPort: 80
    listenAddress: "0.0.0.0"
    protocol: TCP
  - containerPort: 443
    hostPort: 443
    listenAddress: "0.0.0.0"
    protocol: TCP
  - containerPort: 8080
    hostPort: 8080
    listenAddress: "0.0.0.0"
    protocol: TCP
- role: worker
- role: worker
```
```bash
 ❯ kind version
kind v0.33.0 go1.26.7 linux/amd64

~ ❯ kind create cluster --config config.yaml --name lab-devops --kubeconfig config

~ ❯ podman ps -a    
CONTAINER ID  IMAGE                                                                                           COMMAND     CREATED         STATUS         PORTS                                                                                        NAMES
3b03c0a1375f  docker.io/kindest/node@sha256:a1ed56cfb0e7b93589bdf97c8cd566405a265939e3620fc4f5de89adff580ae5              55 seconds ago  Up 55 seconds  0.0.0.0:80->80/tcp, 0.0.0.0:443->443/tcp, 0.0.0.0:8080->8080/tcp, 127.0.0.1:46749->6443/tcp  lab-devops-control-plane
3c80f0fb1781  docker.io/kindest/node@sha256:a1ed56cfb0e7b93589bdf97c8cd566405a265939e3620fc4f5de89adff580ae5              55 seconds ago  Up 55 seconds                                                                                               lab-devops-worker2
d14a8f53f316  docker.io/kindest/node@sha256:a1ed56cfb0e7b93589bdf97c8cd566405a265939e3620fc4f5de89adff580ae5              55 seconds ago  Up 55 seconds                                                                                               lab-devops-worker

```
### Aula 6 - kubeadm: Provisionando VMs com Vagrant

**Vagrantfile:**

```bash
# Usa KVM/libvirt sem precisar passar --provider=libvirt
ENV['VAGRANT_DEFAULT_PROVIDER'] ||= 'libvirt'

Vagrant.configure("2") do |config|
    # ubuntu/jammy64 só existe para VirtualBox; esta é a 22.04 com suporte a libvirt
    config.vm.box = "generic/ubuntu2204"

    # No libvirt o /vagrant usaria NFS (pede sudo e portas liberadas no firewall).
    # Se precisar da pasta, troque por: config.vm.synced_folder ".", "/vagrant", type: "rsync"
    config.vm.synced_folder ".", "/vagrant", disabled: true

    config.ssh.insert_key = false
    config.ssh.private_key_path = ['~/.vagrant.d/insecure_private_key', '~/.ssh/id_rsa']
    config.vm.provision "file", source: "~/.ssh/id_rsa.pub", destination: "~/.ssh/authorized_keys"

    (1..1).each do |i|
        config.vm.define "master-#{i}" do |master|
            master.vm.hostname = "master-#{i}"
            master.vm.network "private_network", ip: "172.89.0.1#{i}"

            master.vm.provider "libvirt" do |lv|
              lv.driver = "kvm"
              lv.cpu_mode = "host-passthrough"
              lv.cpus = 2
              lv.memory = 2048
            end
        end
    end

    (1..2).each do |i|
        config.vm.define "worker-#{i}" do |worker|
            worker.vm.hostname = "worker-#{i}"
            worker.vm.network "private_network", ip: "172.89.0.2#{i}"

            worker.vm.provider "libvirt" do |lv|
              lv.driver = "kvm"
              lv.cpu_mode = "host-passthrough"
              lv.cpus = 1
              lv.memory = 2048
            end
        end
    end
end
```