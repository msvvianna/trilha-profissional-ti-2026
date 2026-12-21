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
