# 🚀 Trilha de Estudos — DevOps, Cloud, Dados & IA

> Plano de estudos de **26/12/2026 a 25/12/2027**, com uma trilha principal em fases, uma trilha secundária e inglês diário. Foco em **Platform Engineering, Cloud (AWS), Observabilidade e Dados**, como base para **Inteligência Artificial**.

![Status](https://img.shields.io/badge/status-em%20andamento-blue)
![Início](https://img.shields.io/badge/in%C3%ADcio-26%2F12%2F2026-green)
![Fim](https://img.shields.io/badge/fim-25%2F12%2F2027-orange)
![Aulas](https://img.shields.io/badge/aulas-2290-purple)
![Cursos](https://img.shields.io/badge/cursos-21-lightgrey)

---

## 📑 Sumário

- [Visão geral](#-visão-geral)
- [Rotina](#-rotina)
- [Cronograma (Gantt)](#-cronograma-gantt)
- [Trilha principal](#-trilha-principal)
  - [Fase 1: Base](#fase-1-base)
  - [Fase 2: Containers](#fase-2-containers)
  - [Fase 3: Orquestração](#fase-3-orquestração)
  - [Fase 4: CI/CD](#fase-4-cicd)
  - [Fase 5: IaC e nuvem](#fase-5-iac-e-nuvem)
  - [Fase 6: Observabilidade](#fase-6-observabilidade)
  - [Fase 7: Service Mesh](#fase-7-service-mesh)
- [Trilha secundária](#-trilha-secundária)
- [Inglês](#-inglês)
- [Próximos cursos](#-próximos-cursos)
- [Já concluídos](#-já-concluídos)
- [Como acompanho o progresso](#-como-acompanho-o-progresso)

---

## 📊 Visão geral

| Trilha | Cursos | Aulas | Ritmo | Início | Fim |
|--------|:------:|------:|:-----:|:------:|:---:|
| Principal | 17 | 1182 | 6 aulas/dia, seg a sex | 26/12/26 | 21/10/27 |
| Secundária | 3 | 743 | 3 aulas/dia, seg a sex | 26/12/26 | 08/12/27 |
| Inglês | 1 | 365 | 1 aula/dia, todos os dias | 26/12/26 | 25/12/27 |
| **Total** | **21** | **2290** | **10 aulas/dia** | **26/12/26** | **25/12/27** |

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

- **Sábado:** lab da semana e aulas atrasadas. O primeiro, 26/12/26, é dia normal de estudo.
- **Domingo:** só inglês.

---

## 📅 Cronograma (Gantt)

```mermaid
gantt
    title Trilha de Estudos 2026–2027
    dateFormat YYYY-MM-DD
    axisFormat %b/%y
    inclusiveEndDates

    section 1. Base
    Git e GitHub                    :2026-12-26, 2026-12-30
    Linux (Udemy)                   :2026-12-31, 2027-02-11

    section 2. Containers
    Docker / Podman                 :2027-02-12, 2027-03-18

    section 3. Orquestração
    Kubernetes (Miller)             :2027-03-19, 2027-04-22
    LinuxTips CKA/CKAD/CKS          :2027-04-23, 2027-05-13

    section 4. CI/CD
    GitHub Actions                  :2027-05-14, 2027-06-03
    Jenkins (Udemy)                 :2027-06-04, 2027-06-23
    GitOps com ArgoCD               :2027-06-24, 2027-07-08

    section 5. IaC e nuvem
    Terraform                       :2027-07-09, 2027-07-28
    Ansible                         :2027-07-29, 2027-09-01

    section 6. Observabilidade
    Prometheus (métricas)           :2027-09-02, 2027-09-03
    Prometheus e Grafana            :2027-09-06, 2027-09-20
    Grafana Loki                    :2027-09-21, 2027-09-21
    Jaeger                          :2027-09-22, 2027-09-23
    OpenTelemetry                   :2027-09-24, 2027-09-30
    Elastic Stack                   :2027-10-01, 2027-10-14

    section 7. Service Mesh
    Service Mesh e Istio            :2027-10-15, 2027-10-21

    section Secundária
    System Design, parte 1          :2026-12-26, 2027-01-26
    Algoritmo Academy               :2027-01-27, 2027-05-18
    AWS na Prática (Udemy)          :2027-05-19, 2027-09-09
    System Design, parte 2          :2027-09-10, 2027-12-08

    section Inglês
    Curso de Inglês (Claude)        :2026-12-26, 2027-12-25
```

---

## 🧭 Trilha principal

**Ritmo:** 6 aulas/dia · **Total:** 1182 aulas

Um bloco por vez. Cada fase termina com uma entrega prática, e as entregas evoluem o mesmo projeto.

### Fase 1: Base

**Entrega:** servidor Linux configurado por script, versionado no Git.

| Status | Curso | Aulas | Início | Fim |
|:------:|-------|------:|:------:|:---:|
| ⬜ | Git e GitHub | 20 | 26/12/26 | 30/12/26 |
| ⬜ | Linux (Udemy) | 171 | 31/12/26 | 11/02/27 |

### Fase 2: Containers

**Entrega:** aplicação com várias imagens rodando em Compose.

| Status | Curso | Aulas | Início | Fim |
|:------:|-------|------:|:------:|:---:|
| ⬜ | Docker / Podman | 122 | 12/02/27 | 18/03/27 |

### Fase 3: Orquestração

**Entrega:** a mesma aplicação no cluster, com Ingress e volume.

| Status | Curso | Aulas | Início | Fim |
|:------:|-------|------:|:------:|:---:|
| ⬜ | Kubernetes (Miller) | 147 | 19/03/27 | 22/04/27 |
| ⬜ | LinuxTips — CKA / CKAD / CKS | 80 | 23/04/27 | 13/05/27 |

### Fase 4: CI/CD

**Entrega:** deploy automático com GitHub Actions e ArgoCD.

| Status | Curso | Aulas | Início | Fim |
|:------:|-------|------:|:------:|:---:|
| ⬜ | GitHub e GitHub Actions | 85 | 14/05/27 | 03/06/27 |
| ⬜ | Jenkins (Udemy) | 80 | 04/06/27 | 23/06/27 |
| ⬜ | GitOps com ArgoCD (LinuxTips) | 51 | 24/06/27 | 08/07/27 |

### Fase 5: IaC e nuvem

**Entrega:** ambiente criado na AWS com Terraform.

| Status | Curso | Aulas | Início | Fim |
|:------:|-------|------:|:------:|:---:|
| ⬜ | Terraform | 80 | 09/07/27 | 28/07/27 |
| ⬜ | Ansible | 149 | 29/07/27 | 01/09/27 |

### Fase 6: Observabilidade

**Entrega:** métricas, logs e traces da aplicação.

| Status | Curso | Aulas | Início | Fim |
|:------:|-------|------:|:------:|:---:|
| ⬜ | Métricas e monitoramento com Prometheus | 10 | 02/09/27 | 03/09/27 |
| ⬜ | Prometheus e Grafana (LinuxTips) | 63 | 06/09/27 | 20/09/27 |
| ⬜ | Registros com Grafana Loki | 5 | 21/09/27 | 21/09/27 |
| ⬜ | Rastreamento com Jaeger | 7 | 22/09/27 | 23/09/27 |
| ⬜ | OpenTelemetry | 27 | 24/09/27 | 30/09/27 |
| ⬜ | Observabilidade com Elastic Stack | 55 | 01/10/27 | 14/10/27 |

### Fase 7: Service Mesh

**Entrega:** tráfego entre os serviços controlado pelo Istio.

| Status | Curso | Aulas | Início | Fim |
|:------:|-------|------:|:------:|:---:|
| ⬜ | Service Mesh e Istio (LinuxTips) | 30 | 15/10/27 | 21/10/27 |

---

## 🧩 Trilha secundária

**Ritmo:** 3 aulas/dia · **Total:** 743 aulas

**Entregas:** notebook de regressão e DBSCAN, aplicação publicada na AWS e desenho de sistema documentado.

| Status | Curso | Aulas | Início | Fim |
|:------:|-------|------:|:------:|:---:|
| ⬜ | System Design, parte 1 (Day 01 a 08): redes, storage, bancos de dados, cache, load balancers e API gateways | 69* | 26/12/26 | 26/01/27 |
| ⬜ | Algoritmo Academy — DBSCAN e Regressão | 240 | 27/01/27 | 18/05/27 |
| ⬜ | AWS na Prática (Udemy) | 245 | 19/05/27 | 09/09/27 |
| ⬜ | System Design, parte 2 (Day 09 a 29): mensageria, Saga, CQRS, resiliência, capacity planning e disaster recovery | 189* | 10/09/27 | 08/12/27 |

\* Divisão estimada. O curso completo de System Design tem 258 aulas.

---

## 💬 Inglês

**Ritmo:** 1 aula/dia, todos os dias · **Total:** 365 aulas

| Status | Curso | Aulas | Início | Fim |
|:------:|-------|------:|:------:|:---:|
| ⬜ | Curso de Inglês com Claude (conversação) | 365 | 26/12/26 | 25/12/27 |

---

## 🔜 Próximos cursos

Ainda sem data, para depois do plano atual: 14 cursos, 1908 aulas.

| Área | Curso | Aulas |
|------|-------|------:|
| AWS | AWS Certified Solutions Architect – Associate (Adrian Cantrill) | 341 |
| AWS | Descomplicando o EKS | 282 |
| Dados e Python | Python para Análise de Dados | 63 |
| Dados e Python | Python FastAPI | 132 |
| IA Generativa | Formação Engenheiro de IA Generativa | 439 |
| Matemática e ML | Cálculo Diferencial e Integral para ML — Modelagem Matemática com Python | 77 |
| Matemática e ML | Álgebra Linear com Python para ML e Modelagem | 54 |
| Matemática e ML | Estatística para Análise de Dados com Python | 68 |
| Matemática e ML | Estatística: Análises de Regressões com Python | 67 |
| Matemática e ML | Séries Temporais com Python | 64 |
| Matemática e ML | Redes Neurais Artificiais com Python | 52 |
| Matemática e ML | Machine Learning: Otimização de Hiperparâmetros com Python | 58 |
| Matemática e ML | Machine Learning com Python | 143 |
| Matemática e ML | Séries Temporais com Redes Neurais Artificiais em Python | 68 |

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

Cada curso ganha anotações, labs e projetos práticos neste repositório. As pastas de 01 a 07 seguem as fases da trilha principal, de 08 a 11 ficam a trilha secundária e o inglês, a partir de 20 ficam os próximos estudos e a partir de 90 o que já foi concluído:

```text
.
├── 01-base/                # Git e Linux
├── 02-containers/          # Docker e Podman
├── 03-orquestracao/        # Kubernetes, CKA, CKAD e CKS
├── 04-ci-cd/               # GitHub Actions, Jenkins e ArgoCD
├── 05-iac/                 # Terraform e Ansible
├── 06-observabilidade/     # Prometheus, Grafana, Loki, Jaeger, OpenTelemetry e Elastic
├── 07-service-mesh/        # Istio
├── 08-system-design/
├── 09-algoritmo-academy/   # DBSCAN e regressão
├── 10-aws/
├── 11-ingles/
├── 21-engenharia-ia/
├── 22-trilha-ia/
├── 90-sql/                 # Concluído
├── 91-redes/               # Concluído
├── img/
└── README.md
```

---

<p align="center"><i>“Consistência vence intensidade.”</i> 📚</p>
