# Linux

## 📅 21/12/2026

### Aula 1 – Introdução sobre o curso

### Aula 2 – O que são distribuições?

#### 1. O que é Kernel e Shell?

- **Kernel (núcleo):** É a parte central do sistema operacional. Responsável por gerenciar o hardware, memória, processador, dispositivos e processos, permitindo a comunicação entre o software e o hardware.
- **Shell (interpretador de comandos):** É a interface que permite ao usuário interagir com o sistema operacional por meio de comandos. Recebe os comandos, interpreta e solicita ao Kernel que execute as operações.

![Imagem 1](../img/Linux/01.png)

#### 2. O que é uma distribuição e o que ela faz?

**Distribuição Linux:** É um sistema operacional baseado no Kernel Linux, que reúne o Kernel, ferramentas, bibliotecas, gerenciador de pacotes e aplicativos.

Sua função é fornecer um ambiente completo e pronto para utilização, facilitando a instalação, configuração e administração do sistema.

![Imagem 2](../img/Linux/02.png)

**Exemplos de distribuições:** Red Hat Enterprise Linux (RHEL), Rocky Linux, Ubuntu, Debian e Fedora.

![Imagem 3](../img/Linux/03.png)

## 📅 22/12/2026

### Aula 3 – CentOS 7

### Aula 4 – Aviso

#### Avisos – CentOS 7

**CentOS descontinuado**

O CentOS foi descontinuado, mas ainda é amplamente utilizado nas empresas e vai continuar funcionando por um bom tempo. Você pode seguir utilizando o CentOS ao longo do treinamento sem maiores problemas, é um conhecimento geral que pode ser aplicado em praticamente qualquer distribuição Linux.

**Rocky Linux**

Caso você queira utilizar um sistema mais recente, é recomendado qualquer outro Red Hat-like, como por exemplo o Rocky Linux:

- [Download Rocky Linux](https://rockylinux.org/download)

**Download do CentOS 7**

Alguns repositórios foram descontinuados para baixar as ISOs do CentOS 7. A recomendação é o FTP da Unicamp, que segue funcionando sem maiores problemas.

- Download CentOS 7 – FTP da Unicamp

#### ERRO: `Could not resolve host: mirrorlist.centos.org`

Ao rodar qualquer interação com o `yum`, você pode encontrar o erro abaixo:

```console
[root@localhost yum.repos.d]# yum update
Loaded plugins: fastestmirror
Loading mirror speeds from cached hostfile
Could not retrieve mirrorlist http://mirrorlist.centos.org/?release=7&arch=x86_64&repo=os&infra=stock error was
14: curl#6 - "Could not resolve host: mirrorlist.centos.org; Unknown error"

One of the configured repositories failed (Unknown), and yum doesn't have enough cached data to continue. At this point the only safe thing yum can do is fail. There are a few ways to work "fix" this:
```

## 📅 23/12/2026

### Aula 5 – Instalação do CentOS 7

- https://vault.centos.org/7.9.2009/isos/x86_64/

### Aula 6 – Instalação CentOS 7 - ATUALIZADO

Isso ocorre em uma instalação limpa do CentOS 7, e a razão é que essa URL de mirrors foi descontinuada, mas você pode usar URLs alternativas. Copie e cole os comandos abaixo em um terminal com usuário root:

```bash
sed -i 's/mirror.centos.org/vault.centos.org/g' /etc/yum.repos.d/*
sed -i 's/^#.*baseurl=http/baseurl=http/g' /etc/yum.repos.d/*
sed -i 's/^mirrorlist=http/#mirrorlist=http/g' /etc/yum.repos.d/*.repo
```

## 📅 /12/2026

### Aula 7 – Instalação do Rocky Linux

- https://rockylinux.org/pt-BR/download

