# 🚀 Trilha de Estudos — AI Engineer & MLOps

> Plano de estudos de **26/12/2026 a 25/12/2027**, com foco em **IA Generativa, MLOps, Kubernetes e Cloud (AWS)**: do desenvolvimento da aplicação de IA até a operação em produção.

![Status](https://img.shields.io/badge/status-em%20andamento-blue)
![Início](https://img.shields.io/badge/in%C3%ADcio-26%2F12%2F2026-green)
![Fim](https://img.shields.io/badge/fim-25%2F12%2F2027-orange)
![Aulas](https://img.shields.io/badge/aulas-2217-purple)
![Cursos](https://img.shields.io/badge/cursos-15-lightgrey)

---

## 📑 Sumário

- [Visão geral](#-visão-geral)
- [Rotina](#-rotina)
- [Cronograma (Gantt)](#-cronograma-gantt)
- [Trilha principal](#-trilha-principal)
  - [Fase 1: Kubernetes e CKA](#fase-1-kubernetes-e-cka)
  - [Fase 2: CI e APIs](#fase-2-ci-e-apis)
  - [Fase 3: IA Generativa](#fase-3-ia-generativa)
  - [Fase 4: MLflow](#fase-4-mlflow)
  - [Fase 5: IaC e GitOps](#fase-5-iac-e-gitops)
  - [Fase 6: Modelos em produção](#fase-6-modelos-em-produção)
  - [Fase 7: Projeto final](#fase-7-projeto-final)
- [Trilha secundária](#-trilha-secundária)
- [Inglês](#-inglês)
- [Próximos cursos](#-próximos-cursos)
- [Já concluídos](#-já-concluídos)
- [Como acompanho o progresso](#-como-acompanho-o-progresso)
- [Estrutura do repositório](#-estrutura-do-repositório)

---

## 📊 Visão geral

| Trilha | Cursos | Aulas | Ritmo | Início | Fim |
|--------|:------:|------:|:-----:|:------:|:---:|
| Principal | 9, mais 4 labs | 1097 | 6 aulas/dia, seg a sex | 26/12/26 | 23/12/27 |
| Secundária | 5 | 755 | 3 aulas/dia, seg a sex | 26/12/26 | 14/12/27 |
| Inglês | 1 | 365 | 1 aula/dia, todos os dias | 26/12/26 | 25/12/27 |
| **Total** | **15** | **2217** | **10 aulas/dia** | **26/12/26** | **25/12/27** |

---

## ⏰ Rotina

São 4h de estudo técnico por dia, com o inglês em horário separado.

| Bloco | Tempo |
|-------|:-----:|
| Trilha principal: 6 aulas | 1h30 |
| Trilha principal: prática em lab | 1h |
| Trilha secundária: 3 aulas | 45 min |
| Trilha secundária: exercícios ou resumo | 30 min |
| Anotações e commit no repositório | 15 min |

- **Dias de lab:** as 2h30 da trilha principal são só de prática.
- **Sábado:** projeto da fase e aulas atrasadas. O primeiro, 26/12/26, é dia normal de estudo.
- **Domingo:** só inglês.

---

## 📅 Cronograma (Gantt)

```mermaid
gantt
    title AI Engineer e MLOps 2026–2027
    dateFormat YYYY-MM-DD
    axisFormat %b/%y
    inclusiveEndDates

    section 1. Kubernetes e CKA
    Git e GitHub :2026-12-26, 2026-12-30
    Kubernetes (Miller) :2026-12-31, 2027-02-03
    LinuxTips CKA, CKAD e CKS :2027-02-04, 2027-02-25
    Lab simulados e prova CKA :2027-02-26, 2027-03-11

    section 2. CI e APIs
    GitHub e GitHub Actions :2027-03-12, 2027-04-01
    Python FastAPI :2027-04-02, 2027-05-03

    section 3. IA Generativa
    Formação Engenheiro de IA Generativa :2027-05-04, 2027-08-13

    section 4. MLflow
    Lab MLflow :2027-08-16, 2027-09-10

    section 5. IaC e GitOps
    Terraform :2027-09-13, 2027-09-30
    GitOps com ArgoCD (LinuxTips) :2027-10-01, 2027-10-13

    section 6. Modelos em produção
    Lab KServe :2027-10-14, 2027-11-03
    Prometheus e Grafana (LinuxTips) :2027-11-04, 2027-11-18

    section 7. Projeto final
    Lab projeto final :2027-11-19, 2027-12-23

    section Secundária
    Algoritmo Academy :2026-12-26, 2027-04-15
    Machine Learning com Python :2027-04-16, 2027-06-22
    Otimização de Hiperparâmetros com Python :2027-06-23, 2027-07-20
    AWS na Prática (Udemy) :2027-07-21, 2027-11-11
    System Design, parte 1 (Day 01 a 08) :2027-11-12, 2027-12-14

    section Inglês
    Curso de Inglês com Claude (conversação) :2026-12-26, 2027-12-25
```

---

## 🧭 Trilha principal

**Ritmo:** 6 aulas/dia · **Total:** 1097 aulas e 70 dias de lab

Um bloco por vez. Cada fase termina com uma entrega prática.

### Fase 1: Kubernetes e CKA

**Entrega:** cluster montado do zero e prova CKA feita.

| Status | Curso | Aulas | Início | Fim | Pasta |
|:------:|-------|------:|:------:|:---:|-------|
| ⬜ | Git e GitHub | 20 | 26/12/26 | 30/12/26 | [`01-base`](01-base/) |
| ⬜ | Kubernetes (Miller) | 147 | 31/12/26 | 03/02/27 | [`03-orquestracao`](03-orquestracao/) |
| ⬜ | LinuxTips: CKA, CKAD e CKS | 80 | 04/02/27 | 25/02/27 | [`03-orquestracao`](03-orquestracao/) |
| ⬜ | Lab: simulados e prova CKA | 10 dias | 26/02/27 | 11/03/27 | [`03-orquestracao`](03-orquestracao/) |

### Fase 2: CI e APIs

**Entrega:** API em FastAPI com testes e build automáticos no GitHub Actions.

| Status | Curso | Aulas | Início | Fim | Pasta |
|:------:|-------|------:|:------:|:---:|-------|
| ⬜ | GitHub e GitHub Actions | 85 | 12/03/27 | 01/04/27 | [`04-ci-cd`](04-ci-cd/) |
| ⬜ | Python FastAPI | 132 | 02/04/27 | 03/05/27 | [`12-fastapi`](12-fastapi/) |

### Fase 3: IA Generativa

**Entrega:** aplicação com RAG servida pela API.

| Status | Curso | Aulas | Início | Fim | Pasta |
|:------:|-------|------:|:------:|:---:|-------|
| ⬜ | Formação Engenheiro de IA Generativa | 439 | 04/05/27 | 13/08/27 | [`21-engenharia-ia`](21-engenharia-ia/) |

### Fase 4: MLflow

**Entrega:** modelo treinado, versionado e registrado.

| Status | Curso | Aulas | Início | Fim | Pasta |
|:------:|-------|------:|:------:|:---:|-------|
| ⬜ | Lab: MLflow | 20 dias | 16/08/27 | 10/09/27 | [`14-mlops`](14-mlops/) |

### Fase 5: IaC e GitOps

**Entrega:** ambiente criado com Terraform e deploy pelo ArgoCD.

| Status | Curso | Aulas | Início | Fim | Pasta |
|:------:|-------|------:|:------:|:---:|-------|
| ⬜ | Terraform | 80 | 13/09/27 | 30/09/27 | [`05-iac`](05-iac/) |
| ⬜ | GitOps com ArgoCD (LinuxTips) | 51 | 01/10/27 | 13/10/27 | [`04-ci-cd`](04-ci-cd/) |

### Fase 6: Modelos em produção

**Entrega:** modelo servido no KServe, com métricas no Grafana.

| Status | Curso | Aulas | Início | Fim | Pasta |
|:------:|-------|------:|:------:|:---:|-------|
| ⬜ | Lab: KServe | 15 dias | 14/10/27 | 03/11/27 | [`14-mlops`](14-mlops/) |
| ⬜ | Prometheus e Grafana (LinuxTips) | 63 | 04/11/27 | 18/11/27 | [`06-observabilidade`](06-observabilidade/) |

### Fase 7: Projeto final

**Entrega:** aplicação de IA completa no Kubernetes, com deploy automático e monitoramento.

| Status | Curso | Aulas | Início | Fim | Pasta |
|:------:|-------|------:|:------:|:---:|-------|
| ⬜ | Lab: projeto final | 25 dias | 19/11/27 | 23/12/27 | [`15-projeto-final`](15-projeto-final/) |

---

## 🧩 Trilha secundária

**Ritmo:** 3 aulas/dia · **Total:** 755 aulas

**Entregas:** notebooks de ML, aplicação publicada na AWS e desenho de sistema documentado.

| Status | Curso | Aulas | Início | Fim | Pasta |
|:------:|-------|------:|:------:|:---:|-------|
| ⬜ | Algoritmo Academy | 240 | 26/12/26 | 15/04/27 | [`09-algoritmo-academy`](09-algoritmo-academy/) |
| ⬜ | Machine Learning com Python | 143 | 16/04/27 | 22/06/27 | [`13-machine-learning`](13-machine-learning/) |
| ⬜ | Otimização de Hiperparâmetros com Python | 58 | 23/06/27 | 20/07/27 | [`13-machine-learning`](13-machine-learning/) |
| ⬜ | AWS na Prática (Udemy) | 245 | 21/07/27 | 11/11/27 | [`10-aws`](10-aws/) |
| ⬜ | System Design, parte 1 (Day 01 a 08)* | 69 | 12/11/27 | 14/12/27 | [`08-system-design`](08-system-design/) |

\* Quantidade de aulas estimada. O curso completo de System Design tem 258 aulas.

**Ordem dos módulos do Algoritmo Academy**

| Bloco | Módulos | Aulas | Até |
|-------|---------|------:|:---:|
| Python | Python Básico, POO, NumPy, Pandas, Seaborn, Client-Server, FastAPI e Scikit-learn | 74 | 28/01/27 |
| Matemática | Básica, Estatística Descritiva, Probabilidade, Álgebra Linear, Cálculo e Otimização | 45 | 18/02/27 |
| Machine Learning | Conceitos Iniciais, Regressão Linear, Regressão Logística, PCA, Cluster, K-Means e DBSCAN | 92 | 02/04/27 |
| Complementares | GMM, Manifold, Grafos, Heurística, Modelagem Matemática e Docker | 29 | 15/04/27 |

---

## 💬 Inglês

**Ritmo:** 1 aula/dia, todos os dias · **Total:** 365 aulas

| Status | Curso | Aulas | Início | Fim | Pasta |
|:------:|-------|------:|:------:|:---:|-------|
| ⬜ | Curso de Inglês com Claude (conversação) | 365 | 26/12/26 | 25/12/27 | [`11-ingles`](11-ingles/) |

---

## 🔜 Próximos cursos

Ainda sem data, nesta ordem de prioridade:

| Área | Curso | Aulas |
|------|-------|------:|
| Observabilidade | OpenTelemetry | 27 |
| Arquitetura | System Design, parte 2 (Day 09 a 29)* | 189 |
| AWS | AWS Certified Solutions Architect – Associate (Adrian Cantrill) | 341 |
| AWS | Descomplicando o EKS | 282 |
| Plataforma | Service Mesh e Istio (LinuxTips) | 30 |
| Observabilidade | Grafana Loki | 5 |
| Observabilidade | Jaeger | 7 |
| Machine Learning | Redes Neurais Artificiais com Python | 52 |

---

## 🎓 Já concluídos

| Status | Assunto | Pasta |
|:------:|---------|-------|
| ✅ | SQL e NoSQL | [`90-sql`](90-sql/) |
| ✅ | Redes | [`91-redes`](91-redes/) |

---

## ✅ Como acompanho o progresso

| Ícone | Significado |
|:-----:|-------------|
| ⬜ | Não iniciado |
| 🟨 | Em andamento |
| ✅ | Concluído |
| ⏸️ | Pausado |

---

## 📁 Estrutura do repositório

As pastas são organizadas por tema. O número não indica a fase: a pasta de cada curso está nas tabelas acima.

```text
.
├── 01-base/                # Git e Linux
├── 02-containers/          # Docker e Podman (consulta)
├── 03-orquestracao/        # Kubernetes e CKA
├── 04-ci-cd/               # GitHub Actions e ArgoCD
├── 05-iac/                 # Terraform
├── 06-observabilidade/     # Prometheus e Grafana
├── 07-service-mesh/        # Istio (próximos cursos)
├── 08-system-design/
├── 09-algoritmo-academy/   # Python, matemática e ML
├── 10-aws/
├── 11-ingles/
├── 12-fastapi/
├── 13-machine-learning/    # ML com Python e hiperparâmetros
├── 14-mlops/               # Labs de MLflow e KServe
├── 15-projeto-final/
├── 21-engenharia-ia/       # Formação Engenheiro de IA Generativa
├── 22-trilha-ia/
├── 90-sql/                 # Concluído
├── 91-redes/               # Concluído
├── docs/                   # Planilha do plano de estudos
├── img/
└── README.md
```

---

<p align="center"><i>“Consistência vence intensidade.”</i> 📚</p>
