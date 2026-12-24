# Modelagem Computacional e algoritmos

## 📅 21/12/2026

### Aula 0 – Introdução ao curso

### Aula 1 – Python Básico: Ambientes

- install vscode
- install pyenv

```bash
pyenv install 3.10.10
pyenv shell 3.10.10
```

Exemplo:

```bash
mkdir curso-python; cd curso-python; code .
python -m venv venv
source venv/bin/activate
pip install pandas
```

```console
~/trilha-profissional-ti-2026/7_IA DBscan Regressão/curso-python main* > echo "print('Hello World!')" > teste.py
~/trilha-profissional-ti-2026/7_IA DBscan Regressão/curso-python main* > python3 teste.py
Hello World!
```

## 📅 22/12/2026

### Aula 2 – Python Básico: Jupyter Notebook

**Instalação: **

```bash
pip install notebook ipykernel scikit-learn pandas numpy matplotlib # Instalar libs
jupyter notebook # Para abrir no browser

```
**Basico:**
- Web ou Local
- Celulas
- Markdown
- code

### Aula 3 – Python Básico: Rodando o codigo

```bash
source venv/bin/activate
echo 'print("Hello World!!!")' > main.py
python main.py
```

## 📅 23/12/2026

### Aula 4 – Python Básico: Tipos basicos de Python


**Tipos escalares e primitivos:**

**• int:** números inteiros sem casas decimais e de precisão arbitrária (ex.: 42, -10). A divisão / sempre retorna float, enquanto // faz divisão inteira.
**• float:** números de ponto flutuante/decimais (ex.: 3.14, -0.5). Atenção a arredondamentos binários clássicos (0.1 + 0.2 não é exatamente 0.3).
**• complex:** números complexos com parte real e imaginária usando j (ex.: 2 + 3j).
**• str:** textos (cadeias de caracteres) entre aspas simples ou duplas (ex.: "olá", 'linux'). É imutável e input() sempre retorna str.
**• bool:** valores lógicos True e False. Na prática, é subclasse de int (True == 1, False == 0).
**• NoneType:** representa ausência de valor (None); costuma ser verificado com is / is not.
**• bytes e bytearray:** sequências de bytes para dados binários (bytes é imutável; bytearray é mutável).

### Aula 5 – Python Básico: Lists, Tuples, dicts, sets ....


**Coleções básicas (muito usadas junto aos tipos primitivos)**

**• list:** ordenada e mutável (ex.: [1, 2, 3]).
**• tuple:** ordenada e imutável (ex.: (1, "a")).
**• dict:** pares chave: valor (ex.: {"host": "srv01", "porta": 22}).
**• set / frozenset:** conjuntos de itens únicos (sem duplicatas); set é mutável e frozenset é imutável. Para conjunto vazio, use set(), já que {} cria um dict.

```python
lista [1,2,3,4,5,6, True, "Rapha", (3j+3j)]
lista
[1, 2, 3, 4, 5, 6, True, 'Rapha', (3+3j)]

lista.append("string")
lista
[1, 2, 3, 4, 5, 6, True, 'Rapha', (3+3j), 'string']

x = lista.pop()
x
(3+3j)

lista
[1, 2, 3, 4, 5, 6, True, 'Rapha']

lista[0]
1

lista[-1]
Rapha

lista[0:4]
[1, 2, 3, 4, 5]
``` 

```python
dicionario = {"nome":"marcos", "idade":"49"}
dicionario["cidade"] = "SP"

dicionario
{"nome":"marcos", "idade":"49", "cidade":"SP"}

dicionario["idade"]
49
``` 


