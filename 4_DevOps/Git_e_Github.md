# Git e Github

## 📅 21/12/2026

### Aula 1 – Introdução do Módulo

### Aula 2 – Introdução ao Git

#### 1. Introdução ao Git

O **Git** é um sistema de controle de versão distribuído utilizado para acompanhar alterações em arquivos e códigos-fonte durante o desenvolvimento de projetos.

Ele permite:

- Registrar o histórico de alterações.
- Recuperar versões anteriores de arquivos.
- Trabalhar em equipe simultaneamente.
- Criar diferentes versões de um projeto.
- Controlar quem realizou cada alteração.

**Exemplo:** Git é muito utilizado por desenvolvedores e profissionais DevOps para controlar versões de aplicações, scripts e arquivos YAML do Kubernetes.

#### 2. Ferramentas centralizadas e descentralizadas

Existem dois modelos principais de controle de versão:

**Centralizado (CVCS)**

Possui um servidor central onde fica armazenado o histórico do projeto. Os usuários precisam se conectar ao servidor para acessar e compartilhar alterações.

Exemplo: SVN (Subversion).

**Descentralizado ou distribuído (DVCS)**

Cada desenvolvedor possui uma cópia completa do repositório, incluindo o histórico de alterações. É possível trabalhar localmente e sincronizar posteriormente com o servidor remoto.

Exemplo: Git.

| Característica          | Centralizado     | Descentralizado |
|-------------------------|------------------|-----------------|
| Histórico               | Servidor central | Cada cópia      |
| Trabalho offline        | Limitado         | Sim             |
| Dependência do servidor | Maior            | Menor           |
| Exemplo                 | SVN              | Git             |

#### 3. Repositório local e remoto

Um repositório é o local onde ficam armazenados os arquivos e o histórico de alterações de um projeto.

- **Repositório local:** fica armazenado no computador do desenvolvedor. Permite criar arquivos, realizar commits e trabalhar sem conexão com a internet.
- **Repositório remoto:** fica hospedado em um servidor ou plataforma, como GitHub, GitLab ou Bitbucket. Permite compartilhar o projeto e trabalhar em equipe.

Principais comandos:

```bash
git clone URL # Clona um repositório remoto
git pull # Atualiza o repositório local
git push # Envia alterações para o remoto
git fetch # Busca atualizações do remoto
```

#### 4. Commit

O **commit** é o registro de um conjunto de alterações realizadas no repositório.

Cada commit possui:

- Identificador único (hash).
- Autor da alteração.
- Data e horário.
- Mensagem descrevendo a mudança.
- Referência ao estado anterior do projeto.

Exemplo:

```bash
git add arquivo.txt
git commit -m "Adiciona arquivo de configuração"
```

O commit registra as alterações no repositório local. Para enviá-las ao repositório remoto, utilizamos:

```bash
git push
```

#### 5. Branches (Ramificações)

Branches são ramificações do projeto que permitem desenvolver funcionalidades, corrigir erros e realizar testes sem modificar diretamente a versão principal.

Exemplo de utilização:

- *main*: versão principal e estável do projeto.
- *develop*: desenvolvimento de novas funcionalidades.
- *feature*: implementação de novas funcionalidades.
- *hotfix*: correção urgente de problemas.

Principais comandos:

```bash
git branch # Lista as branches
git branch feature-login # Cria uma branch
git switch feature-login # Acessa uma branch
git merge feature-login # Integra alterações
git branch -d feature-login # Exclui uma branch
```

![Imagem 1](../img/Git_e_Github/01.png)

### Resumo dos principais conceitos

| Conceito    | Significado                                          |
|-------------|------------------------------------------------------|
| Git         | Sistema de controle de versão.                       |
| Repositório | Local onde ficam os arquivos e histórico do projeto. |
| Local       | Repositório armazenado no computador.                |
| Remoto      | Repositório hospedado em um servidor.                |
| Commit      | Registro de alterações realizadas.                   |
| Branch      | Ramificação independente do projeto.                 |
| Push        | Envia alterações para o remoto.                      |
| Pull        | Busca e integra atualizações do remoto.              |
| Merge       | Combina alterações de diferentes branches.           |
| Clone       | Cria uma cópia local de um repositório remoto.       |

**Para memorizar:** Git controla o histórico das alterações, commit registra as mudanças, branch permite trabalhar em paralelo, push envia alterações e pull atualiza o repositório local.

**Dica para sua carreira DevOps:** dominar Git é fundamental para trabalhar com pipelines CI/CD, GitOps, Kubernetes, OpenShift e versionamento de arquivos de infraestrutura.

## 📅 22/12/2026

### Aula 3 – Como instalar o Git na sua máquina

**Windows:** 
```bash
winget install --id Git.Git -e --source winget
```

**Linux:** 
```bash
sudo dnf install git -y
```
### Aula 4 – Configuração Inicial e Primeiro Repositório Git
Configuração inicial:

```bash
git config --list # Listar configurações
git config --global user.name "Marcos Santana Viana" # Configurar o usuario
git config --global user.email "msvvianna@gmail.com" # Configurar o e-mail
git config --global core.editor code # Escolher o editor
git config --global init.defaultBranch main # Definir a Branch default
git config --list
```
Escopo de configuração:

**Global:** Somente para o usuario que configurou
```bash
cat ~/.gitconfig
```

**Escopo de Sistema:** Configuração para todos os usuários
```bash
sudo git config --system core.editor vim
```

**Escopo de projeto:** Configuração para um projeto especifico

**Hierarquia:** Escopo de projeto > Escopo de Usuario > Escopo de sistema

**Primeiro repositório:**
```bash
mkdir -p /aula/repositorio
git init
cd .git
ls
```

## 📅 22/12/2026

### Aula 5 – Gerenciamento de Arquivos

### Aula 6 – Gerenciamento de Commits
