# Trilha IA — AI Platform Engineer → AI Engineer/FDE

Diário de estudos da trilha, recomeçada do zero em 26/12/2026.

- **Fase 1: AI Platform Engineer** — 26/12/2026 → 19/08/2027
- **Fase 2: AI Engineer + FDE** — 20/08/2027 → 11/05/2028
- **Ritmo:** 1h30 por dia, 7 dias por semana · Inglês: 30 min por dia
- **Certificações:** CKA (03/2027) · AWS SAA (06/2027) · AWS MLA (08/2027) · AWS GenAI Developer (01/2028)

## Progresso

| Aula | Data | Python | Kubernetes | Status |
|---|---|---|---|---|
| 01 | 26/12/2026 | `print`, variáveis, tipos, `type()`, f-string | Pods: run, get, describe, logs, exec, YAML, apply, delete | ✅ |
| 02 | — | `input()` e conversão de tipos | Deployments: escalar, atualizar, rollback | ⏳ |

---

## Aula 01 — 26/12/2026

### Preparação do ambiente

```bash
cd ~/trilha-profissional-ti-2026/22-trilha-ia
rm -rf .venv && python3 -m venv .venv
source .venv/bin/activate
mkdir -p aula01
```

| Comando | O que faz |
|---|---|
| `rm -rf .venv` | Apaga o venv antigo: ele guarda o caminho da pasta e quebra quando a pasta é renomeada (`10_trilha-ia` → `22-trilha-ia`) |
| `python3 -m venv .venv` | Cria um ambiente Python isolado para o projeto |
| `source .venv/bin/activate` | Ativa o venv (o prompt passa a mostrar `(.venv)`) |

### Parte 1: Python — variáveis e tipos

**`print`: mostra na tela**
```python
print("Olá, Marcos")
print(10 + 5)
```

**Variável: uma caixa com nome que guarda um valor**
```python
nome = "cp1"
memoria = 4
```
O `=` significa "guarde em", não "igual". `memoria = 4` = "guarde 4 na caixa memoria".

**Os 4 tipos básicos**

| Tipo | Nome | Exemplo |
|---|---|---|
| `str` | texto (sempre entre aspas) | `"cp1"` |
| `int` | número inteiro | `4` |
| `float` | número com casa decimal | `62.38` |
| `bool` | verdadeiro ou falso | `True` / `False` |

**`type()`: descobre o tipo**
```python
print(type("cp1"))    # <class 'str'>
print(type(4))        # <class 'int'>
print(type(62.38))    # <class 'float'>
print(type(True))     # <class 'bool'>
```

**f-string: mistura texto com variável**
```python
nome = "cp1"
memoria = 4
print(f"O nó {nome} tem {memoria} GB de RAM")
print(f"Com o dobro: {memoria * 2} GB")   # contas também valem dentro das { }
```

**Pegadinhas**
```python
print("4" + "4")   # 44  -> junta textos
print(4 + 4)       # 8   -> soma números
print(type("True"))  # <class 'str'>  -> com aspas é texto
print(type(True))    # <class 'bool'>
```
As aspas transformam qualquer coisa em texto. Tudo que vem de `input()`, de arquivos ou de comandos chega como **texto** e precisa ser convertido (próxima aula).

**Exercícios — `aula01/exercicios.py`**
```python
servidor = "w1"
cpus = 2
disco_gb = 40.5
ativo = True

print(type(servidor))
print(type(cpus))
print(type(disco_gb))
print(type(ativo))

print(f"Servidor {servidor} | {cpus} CPUs | {disco_gb} GB | ativo: {ativo}")

ram_gb = 4
print(f"Com o dobro: {ram_gb * 2} GB")
```

**Saída**
```
<class 'str'>
<class 'int'>
<class 'float'>
<class 'bool'>
Servidor w1 | 2 CPUs | 40.5 GB | ativo: True
Com o dobro: 8 GB
```

### Parte 2: Kubernetes — Pods

**O que é um Pod:** a menor unidade do Kubernetes. Um "envelope" que roda um ou mais containers juntos, com o mesmo IP e o mesmo storage. Na prática, quase sempre 1 container por pod. O Kubernetes nunca roda containers soltos, só pods.

**Comandos**

| Comando | O que faz |
|---|---|
| `kubectl run meu-nginx --image=nginx` | Cria um pod com a imagem nginx |
| `kubectl get pods -o wide` | Lista os pods com nó e IP |
| `kubectl get pod caixa -o wide` | Mostra só o pod pedido (sem precisar de `grep`) |
| `kubectl describe pod meu-nginx` | Detalhes do pod; a seção **Events** conta a história (agendamento, download da imagem, início) — primeiro lugar para olhar quando algo dá errado |
| `kubectl logs meu-nginx` | Logs do container |
| `kubectl exec -it meu-nginx -- bash` | Abre um shell dentro do container |
| `kubectl exec caixa -- ls /` | Executa um comando no container sem entrar no shell |
| `kubectl run teste --image=nginx --dry-run=client -o yaml` | Gera o YAML sem criar nada (truque essencial para a CKA) |
| `kubectl apply -f arquivo.yaml` | Cria ou atualiza o objeto a partir do arquivo |
| `kubectl delete pod caixa web2` | Apaga um ou mais pods |

**Exercícios**
```bash
# 1. Pod busybox dormindo 1 hora
kubectl run caixa --image=busybox -- sleep 3600

# 2. Em qual nó e com qual IP?
kubectl get pod caixa -o wide
#   caixa  1/1  Running  0  15m  10.244.190.71  w1

# 3. Comando dentro do pod sem entrar no shell
kubectl exec caixa -- ls /

# 4. Gerar YAML, criar a partir do arquivo
kubectl run web2 --image=nginx --dry-run=client -o yaml > web2.yaml
cat web2.yaml
kubectl apply -f web2.yaml
kubectl get pod web2

# 5. Limpar
kubectl delete pod caixa web2
```

- O IP `10.244.190.71` está no bloco do **w1** (o Calico reserva uma faixa por nó).
- `kubectl exec caixa -- ls` e `ls /` deram o mesmo resultado porque o diretório de trabalho do busybox já é `/`. Ser explícito evita surpresas.
- `pod/web2 unchanged`: o `apply` compara o arquivo com o cluster e não mexe se nada mudou — **idempotência** (mesmo princípio do Ansible).

**Anatomia do YAML (`web2.yaml`)**
```yaml
apiVersion: v1
kind: Pod
metadata:
  labels:
    run: web2
  name: web2
spec:
  containers:
  - image: nginx
    name: web2
    resources: {}
  dnsPolicy: ClusterFirst
  restartPolicy: Always
status: {}
```

| Linha | Significado |
|---|---|
| `apiVersion: v1` | Versão da API que define o objeto |
| `kind: Pod` | Tipo do objeto (Pod, Deployment, Service...) |
| `metadata` | Identificação do objeto |
| `labels: run: web2` | Etiqueta chave: valor para filtrar e agrupar (usada pelos Services) |
| `name: web2` | Nome do objeto |
| `spec` | **Estado desejado** — o que você quer |
| `containers` / `- image` | Lista de containers (`-` = item da lista) e a imagem |
| `resources: {}` | Limites de CPU/memória (vazio = sem limite) |
| `restartPolicy: Always` | O kubelet reinicia o container se ele morrer |
| `status` | **Estado real** — preenchido pelo Kubernetes |

**Ideia central do Kubernetes:** você declara o `spec` (desejado), o cluster reporta o `status` (real), e os controllers trabalham continuamente para o real ficar igual ao desejado.

### Próxima: Aula 02
- **Python:** `input()` e conversão de tipos (`int()`, `float()`, `str()`).
- **Kubernetes:** Deployments — escalar, atualizar a imagem e fazer rollback.
