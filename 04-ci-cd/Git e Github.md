# Git e Github

## 📅 26/12/2026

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

### Aula 5 – Gerenciamento de Arquivos

```bash
cd /aula/repositorio
touch arquivo.txt
git status
git add .
git commit -m "Adicionado arquivo txt"
```

### Aula 6 – Gerenciamento de Commits

# Comandos Git: aula prática

Comandos usados na aula, em ordem lógica de execução, com uma breve explicação de cada um.

## 1. Preparando o ambiente

```bash
mkdir -p aula/repositorio
```
Cria a pasta `repositorio` dentro de `aula`. O `-p` cria também as pastas intermediárias que não existirem.

```bash
cd aula/repositorio
```
Entra na pasta criada.

```bash
touch arquivo.txt
```
Cria um arquivo vazio (se ele já existir, apenas atualiza a data de modificação).

> **Atenção:** na aula, o `touch` foi executado antes do `git init`. A ordem não importa: o Git só passa a controlar o arquivo depois do `git add`.

## 2. Criando o repositório e o primeiro commit

```bash
git init
```
Transforma a pasta atual em um repositório Git, criando a subpasta oculta `.git`, onde fica todo o histórico.

```bash
git add .
```
Adiciona à *staging area* (área de preparação) as alterações da pasta atual e das subpastas, incluindo arquivos novos.

```bash
git commit -m "Adicionado arquivo.txt"
```
Grava no histórico o que está na staging area. O `-m` informa a mensagem do commit.

```bash
git status
```
Mostra a branch atual e a situação dos arquivos: modificados, preparados para commit ou não rastreados. A mensagem `nothing to commit, working tree clean` indica que não há nada pendente.

## 3. Alterando o arquivo

```bash
echo "Oi teste 2" >> arquivo.txt
```
Acrescenta o texto ao final do arquivo. Com `>>` o conteúdo é mantido; com um único `>` ele seria sobrescrito.

```bash
ls
```
Lista os arquivos da pasta.

```bash
git status
```
Agora mostra `arquivo.txt` como `modified`, em *Changes not staged for commit*: foi alterado, mas ainda não passou pelo `git add`.

```bash
git add .
git commit -m "Nova alteração no arquivo.txt"
```
Prepara a alteração e a grava em um novo commit.

## 4. Commit rápido

```bash
echo "Novo teste" >> arquivo.txt
git commit -a -m "Commit rapido para o rquivo.txt"
```
O `-a` prepara automaticamente os arquivos modificados ou removidos, dispensando o `git add`. Só vale para arquivos **já rastreados**: arquivos novos ainda precisam do `git add`.

## 5. Editando e removendo uma linha

```bash
vim arquivo.txt
```
Abre o arquivo no editor Vim. Na aula, o texto `Oi teste 2` foi apagado, deixando uma linha em branco no lugar.

```bash
git commit -a -m "Removendo uma linha do arquivo.txt"
```
Grava essa edição em um novo commit (`8d6d65f`).

## 6. Consultando o histórico

```bash
git log -p arquivo.txt
```
Lista os commits que alteraram o arquivo, do mais recente para o mais antigo. O `-p` exibe também o que mudou em cada um: `+` é linha adicionada e `-` é linha removida. Para sair, pressione `q`.

## 7. Visitando um commit antigo

```bash
git checkout e631eeda572a8715a53b627de495851f1e4773d8
```
Coloca os arquivos no estado daquele commit. O Git entra em *detached HEAD*, ou seja, fora de qualquer branch: ideal para consultar. Os primeiros caracteres do hash já bastam (`git checkout e631eed`).

```bash
cat arquivo.txt
```
Exibe o conteúdo do arquivo, aqui na versão antiga, com as duas linhas.

```bash
git checkout main
```
Volta para a branch `main`, no commit mais recente. Equivalente moderno: `git switch main`.

## 8. Desfazendo commits

```bash
git reset --soft HEAD~1
```
Desfaz o último commit, mas **mantém as alterações** na staging area, prontas para um novo commit. `HEAD~1` significa "um commit antes do atual".

```bash
git status
```
Confirma que a alteração continua lá, em *Changes to be committed*.

```bash
git reset --hard
```
**Descarta** as alterações não commitadas dos arquivos rastreados e volta ao último commit. Sem informar um commit, usa o `HEAD` atual, que na aula já era o `e631eed`. Por isso o `cat` final mostrou de novo as duas linhas.

> **Cuidado:** o que nunca foi commitado e é descartado com `--hard` normalmente não pode ser recuperado. Já um commit desfeito, como o `8d6d65f`, ainda pode ser localizado por um tempo com `git reflog`.

### Tipos de reset

| Comando | Desfaz o commit | Staging area | Arquivos |
|---|---|---|---|
| `git reset --soft HEAD~1` | Sim | Mantém | Mantém |
| `git reset HEAD~1` (padrão, `--mixed`) | Sim | Limpa | Mantém |
| `git reset --hard HEAD~1` | Sim | Limpa | **Descarta as alterações** |

## Resumo rápido

| Comando | O que faz |
|---|---|
| `git init` | Cria o repositório |
| `git status` | Mostra a situação dos arquivos |
| `git add .` | Prepara as alterações para o commit |
| `git commit -m "msg"` | Grava as alterações preparadas |
| `git commit -a -m "msg"` | Prepara e grava arquivos já rastreados |
| `git log -p <arquivo>` | Mostra o histórico com as diferenças |
| `git checkout <hash>` | Visita um commit antigo |
| `git checkout main` | Volta para a branch `main` |
| `git reset --soft HEAD~1` | Desfaz o último commit e mantém as alterações |
| `git reset --hard` | Descarta alterações não commitadas |
