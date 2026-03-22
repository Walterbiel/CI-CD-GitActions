# CI/CD com GitHub Actions — Guia Completo e Prático

> Aprenda CI/CD do zero com exemplos reais, comentados linha a linha, usando GitHub Actions.

![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)

---

## Sumário

- [Visão Geral](#visão-geral)
- [O que você vai aprender](#o-que-você-vai-aprender)
- [Arquitetura do Projeto](#arquitetura-do-projeto)
- [Estrutura de Pastas](#estrutura-de-pastas)
- [Tecnologias Utilizadas](#tecnologias-utilizadas)
- [Pré-requisitos](#pré-requisitos)
- [Como Instalar](#como-instalar)
- [Como Executar](#como-executar)
- [Como Testar](#como-testar)
- [Os 8 Workflows Explicados](#os-8-workflows-explicados)
- [Fluxo Completo de CI/CD](#fluxo-completo-de-cicd)
- [Configurando Secrets e Environments](#configurando-secrets-e-environments)
- [Boas Práticas Aplicadas](#boas-práticas-aplicadas)
- [Possíveis Melhorias](#possíveis-melhorias)
- [Autor](#autor)

---

## Visão Geral

Este repositório é um **laboratório prático de CI/CD com GitHub Actions**, construído para ensinar desde o primeiro workflow até estratégias avançadas de deploy em produção com aprovação manual.

O projeto usa uma **API REST em Python (Flask)** como aplicação de exemplo — simples o suficiente para não distrair do foco, mas completa o suficiente para demonstrar cenários reais.

Todo o código é **comentado linha a linha** para que você entenda não só o que está acontecendo, mas *por quê*.

---

## O que você vai aprender

| Conceito | Arquivo |
|----------|---------|
| Estrutura básica de um workflow | `01-hello-world.yml` |
| CI completo: lint, testes, build | `02-ci-python.yml` |
| Matriz de testes (múltiplos OS/versões) | `03-matrix-tests.yml` |
| Deploy automático para staging | `04-deploy-staging.yml` |
| Deploy para produção com aprovação manual | `05-deploy-producao.yml` |
| Workflows agendados (cron) | `06-agendado.yml` |
| Trigger manual com formulário de inputs | `07-trigger-manual.yml` |
| Workflows reutilizáveis | `08-workflow-reutilizavel.yml` |

---

## Arquitetura do Projeto

```
┌─────────────────────────────────────────────────────────┐
│                    FLUXO CI/CD                           │
│                                                          │
│  Developer                                               │
│     │                                                    │
│     ├─ git push → branch feature/*                      │
│     │               │                                   │
│     │               ▼                                   │
│     │         CI Pipeline                               │
│     │         ├── Lint (flake8, black, isort)           │
│     │         ├── Testes Unitários (pytest)             │
│     │         ├── Testes de Integração                  │
│     │         └── Cobertura de Código                   │
│     │                                                    │
│     ├─ merge → develop                                  │
│     │               │                                   │
│     │               ▼                                   │
│     │         Deploy Staging (automático)               │
│     │         └── https://app-staging.exemplo.com       │
│     │                                                    │
│     └─ git tag v1.x.x → main                           │
│                     │                                   │
│                     ▼                                   │
│               Aprovação Manual ← Reviewer               │
│                     │                                   │
│                     ▼                                   │
│               Deploy Produção                           │
│               └── https://app.exemplo.com               │
└─────────────────────────────────────────────────────────┘
```

---

## Estrutura de Pastas

```
23 - CI-CD com GitHub Actions/
│
├── .github/
│   └── workflows/                    ← Todos os workflows ficam aqui
│       ├── 01-hello-world.yml        ← Introdução: conceitos básicos
│       ├── 02-ci-python.yml          ← CI completo com lint + testes
│       ├── 03-matrix-tests.yml       ← Testes em múltiplas versões/OS
│       ├── 04-deploy-staging.yml     ← Deploy automático para staging
│       ├── 05-deploy-producao.yml    ← Deploy com aprovação manual
│       ├── 06-agendado.yml           ← Tarefas agendadas (cron)
│       ├── 07-trigger-manual.yml     ← Formulário de inputs manuais
│       └── 08-workflow-reutilizavel.yml ← Workflow como função
│
├── src/
│   └── app/
│       ├── __init__.py
│       ├── calculadora.py            ← Lógica de negócio (alvo dos testes)
│       └── main.py                   ← API Flask com endpoints REST
│
├── tests/
│   ├── __init__.py
│   ├── test_calculadora.py           ← Testes unitários
│   └── test_api.py                   ← Testes de integração da API
│
├── docs/
│   ├── conceitos.md                  ← Teoria: CI/CD, GitHub Actions
│   └── boas-praticas.md              ← Guia de boas práticas
│
├── scripts/
│   ├── setup.sh                      ← Configura ambiente local
│   └── deploy.sh                     ← Simula deploy
│
├── .gitignore
├── requirements.txt                  ← Dependências de produção
├── requirements-dev.txt              ← Dependências de desenvolvimento
└── README.md
```

---

## Tecnologias Utilizadas

| Tecnologia | Versão | Papel no Projeto |
|------------|--------|-----------------|
| **Python** | 3.9+ | Linguagem principal |
| **Flask** | 2.3+ | Framework web para a API de exemplo |
| **pytest** | 7.4+ | Framework de testes |
| **pytest-cov** | 4.1+ | Relatório de cobertura de código |
| **flake8** | 6.1+ | Linter: detecta erros de estilo |
| **black** | 23+ | Formatador automático de código |
| **isort** | 5.12+ | Organiza imports automaticamente |
| **GitHub Actions** | — | Plataforma de CI/CD |

---

## Pré-requisitos

- **Python 3.9+** instalado
- **Git** configurado
- **Conta no GitHub** (para ver os workflows rodando)
- Editor de código (VS Code recomendado)

---

## Como Instalar

### 1. Clone o repositório
```bash
git clone https://github.com/Walterbiel/23---CI-CD-com-GitHub-Actions.git
cd "23 - CI-CD com GitHub Actions"
```

### 2. Execute o script de setup (Linux/Mac)
```bash
chmod +x scripts/setup.sh
./scripts/setup.sh
```

### Ou instale manualmente (todos os sistemas)
```bash
# Crie o ambiente virtual
python -m venv .venv

# Ative (Linux/Mac)
source .venv/bin/activate

# Ative (Windows)
.venv\Scripts\activate

# Instale as dependências
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

---

## Como Executar

### Rodar a API localmente
```bash
python -m src.app.main
```

A API estará disponível em `http://localhost:5000`.

### Testar os endpoints
```bash
# Health check
curl http://localhost:5000/health

# Somar
curl -X POST http://localhost:5000/calcular/somar \
  -H "Content-Type: application/json" \
  -d '{"a": 10, "b": 5}'

# Dividir por zero (retorna erro 422)
curl -X POST http://localhost:5000/calcular/dividir \
  -H "Content-Type: application/json" \
  -d '{"a": 10, "b": 0}'

# Média de uma lista
curl -X POST http://localhost:5000/calcular/media \
  -H "Content-Type: application/json" \
  -d '{"numeros": [10, 20, 30, 40, 50]}'
```

---

## Como Testar

### Rodar todos os testes
```bash
pytest tests/ -v
```

### Rodar apenas testes unitários
```bash
pytest tests/test_calculadora.py -v
```

### Rodar apenas testes de integração (API)
```bash
pytest tests/test_api.py -v
```

### Rodar com relatório de cobertura
```bash
pytest tests/ --cov=src --cov-report=term-missing
```

### Rodar com relatório HTML (abre no navegador)
```bash
pytest tests/ --cov=src --cov-report=html
# Abrir: htmlcov/index.html
```

### Verificar qualidade do código
```bash
flake8 src/ tests/ --max-line-length=120
black --check src/ tests/
isort --check-only src/ tests/
```

---

## Os 8 Workflows Explicados

### 01 — Hello World
**Arquivo:** `.github/workflows/01-hello-world.yml`

O ponto de entrada. Mostra a estrutura mínima de um workflow:

```
Trigger (push/PR/manual)
    └── Job
         └── Steps
              ├── echo "mensagem"
              └── variáveis do GitHub (${{ github.actor }}, ${{ github.sha }})
```

**Conceitos:** `name`, `on`, `jobs`, `runs-on`, `steps`, `run`, `workflow_dispatch`

---

### 02 — CI Python
**Arquivo:** `.github/workflows/02-ci-python.yml`

O workflow de CI mais importante. Roda em cada push e PR:

```
Push/PR
  └── Job: lint
       ├── Checkout
       ├── Setup Python
       ├── Cache pip
       ├── Black (formatação)
       ├── isort (imports)
       └── flake8 (qualidade)
            │
            ▼ (precisa que lint passe)
  └── Job: testes
       ├── pytest + cobertura
       └── Upload relatório (artifact)
            │
            ▼ (precisa que testes passem)
  └── Job: build
       └── Verifica se app inicializa
```

**Conceitos:** `needs`, `cache`, `env` global, `artifacts`, `if: always()`, `if: success()`

---

### 03 — Matrix Tests
**Arquivo:** `.github/workflows/03-matrix-tests.yml`

Roda os testes em múltiplas versões do Python e sistemas operacionais simultaneamente:

```
Matrix: 3 OS × 3 versões Python = até 9 jobs em paralelo

ubuntu   × Python 3.9
ubuntu   × Python 3.11
ubuntu   × Python 3.12
windows  × Python 3.11    (3.9 excluído via "exclude")
windows  × Python 3.12
macos    × Python 3.11
macos    × Python 3.12
ubuntu   × Python 3.10    (adicionado via "include")
```

**Conceitos:** `strategy.matrix`, `exclude`, `include`, `fail-fast`, `max-parallel`

---

### 04 — Deploy Staging
**Arquivo:** `.github/workflows/04-deploy-staging.yml`

Deploy automático para o ambiente de homologação quando há push em `develop`:

```
Push → develop
  └── Job: ci (testes)
       └── Job: build
            ├── Gera versão (output)
            ├── Prepara artefatos
            └── Upload artifact
                 └── Job: deploy-staging
                      ├── Download artifact
                      ├── Deploy
                      └── Health check
```

**Conceitos:** `outputs` entre steps e jobs, `environment`, `download-artifact`, `permissions`

---

### 05 — Deploy Produção
**Arquivo:** `.github/workflows/05-deploy-producao.yml`

Deploy controlado para produção, ativado por tags de versão:

```
git tag v1.2.3
  └── Job: validacao (testes rigorosos)
       └── Job: aguardar-aprovacao ← PAUSA aqui, espera aprovação humana
            └── Job: deploy-producao
                 └── Job: criar-release (GitHub Release)
                      └── Job: rollback (APENAS se deploy falhou)
```

**Conceitos:** `push tags`, `environment required reviewers`, `concurrency`, `create-release`, `GITHUB_TOKEN`, rollback com `if: failure()`

---

### 06 — Agendado
**Arquivo:** `.github/workflows/06-agendado.yml`

Tarefas que rodam automaticamente em horários predefinidos:

```
Cron: "0 9 * * *"    → Todo dia às 6h Brasília
Cron: "0 11 * * 1"   → Toda segunda às 8h Brasília
Cron: "0 0 1 * *"    → Primeiro dia de cada mês

  └── Job: relatorio-diario
  └── Job: limpeza
  └── Job: health-check
```

**Conceitos:** `schedule`, sintaxe cron, fusos horários (UTC vs BRT), `if: always()`

---

### 07 — Trigger Manual
**Arquivo:** `.github/workflows/07-trigger-manual.yml`

Formulário na UI do GitHub para disparar deploys com parâmetros:

```
UI GitHub → Run workflow
  ├── Ambiente: [staging / producao / homologacao]
  ├── Versão: "1.2.3"
  ├── Executar testes? [✓]
  ├── Modo verbose? [ ]
  ├── Réplicas: 2
  └── Nota: "Deploy emergencial"
       │
       ▼
  Job: validar-parametros
  Job: testes (se executar_testes == true)
  Job: deploy
```

**Conceitos:** `workflow_dispatch.inputs`, tipos de input (string, boolean, choice, number), condicionais baseadas em inputs

---

### 08 — Workflow Reutilizável
**Arquivo:** `.github/workflows/08-workflow-reutilizavel.yml`

Define um workflow como "função" que pode ser chamado por outros workflows:

```yaml
# Em outro workflow:
jobs:
  deploy-staging:
    uses: ./.github/workflows/08-workflow-reutilizavel.yml
    with:
      ambiente: "staging"
      versao: "1.2.3"
    secrets:
      DEPLOY_KEY: ${{ secrets.STAGING_DEPLOY_KEY }}
```

**Conceitos:** `workflow_call`, inputs/outputs/secrets para workflows reutilizáveis, DRY principle

---

## Fluxo Completo de CI/CD

```
┌──────────────────────────────────────────────────────────────┐
│                    GITFLOW + CI/CD                           │
│                                                              │
│  1. Dev cria branch feature/nova-funcionalidade             │
│  2. Dev desenvolve + escreve testes                         │
│  3. git push feature/*                                      │
│       → CI roda: lint + testes (workflow 02)                │
│                                                              │
│  4. Dev abre Pull Request → develop                         │
│       → CI roda novamente no PR                             │
│       → Code review por colega                              │
│                                                              │
│  5. PR aprovado + CI verde → merge em develop               │
│       → Deploy automático para STAGING (workflow 04)        │
│       → QA valida em staging                                │
│                                                              │
│  6. Release aprovada → git tag v1.2.3                       │
│       → Workflow 05 inicia                                  │
│       → Aguarda aprovação manual                            │
│       → Deploy para PRODUÇÃO                                │
│       → GitHub Release criada automaticamente               │
│                                                              │
│  7. Todos os dias às 6h → Workflow 06 roda                  │
│       → Relatório de qualidade                              │
│       → Health check da aplicação                           │
└──────────────────────────────────────────────────────────────┘
```

---

## Configurando Secrets e Environments

### Criar um Secret
```
Repositório → Settings → Secrets and variables → Actions
→ New repository secret
→ Name: DEPLOY_KEY
→ Value: (conteúdo do secret)
```

### Criar um Environment
```
Repositório → Settings → Environments → New environment
→ Name: production
→ Required reviewers: (adicionar usuários aprovadores)
→ Environment secrets: (adicionar secrets específicos)
```

### Secrets mais comuns
| Secret | Para que serve |
|--------|---------------|
| `STAGING_DEPLOY_KEY` | Chave SSH para servidor de staging |
| `PRODUCTION_DEPLOY_KEY` | Chave SSH para servidor de produção |
| `AWS_ACCESS_KEY_ID` | Chave de acesso AWS |
| `AWS_SECRET_ACCESS_KEY` | Secret key AWS |
| `DOCKER_USERNAME` | Login do Docker Hub |
| `DOCKER_PASSWORD` | Senha do Docker Hub |
| `SLACK_WEBHOOK_URL` | Para notificações no Slack |

---

## Boas Práticas Aplicadas

| Prática | Onde aplicada |
|---------|--------------|
| Versionar actions (`@v4`) | Todos os workflows |
| Cache de dependências | Workflows 02, 03, 04 |
| Jobs dependentes com `needs` | Workflows 02, 04, 05 |
| `if: always()` em artifacts | Workflow 02 |
| Environment com proteção | Workflows 04, 05 |
| Rollback automático | Workflow 05 |
| `concurrency` anti-conflito | Workflow 05 |
| Aprovação manual em prod | Workflow 05 |
| Cron com fuso horário | Workflow 06 |
| Inputs validados | Workflow 07 |
| DRY com reusable workflows | Workflow 08 |

---

## Possíveis Melhorias

- **Notificações no Slack/Teams** — Enviar mensagem quando deploy falhar ou tiver sucesso
- **SonarQube/SonarCloud** — Análise estática de código mais profunda
- **Docker + Container Registry** — Build e push de imagem Docker no CI
- **Terraform** — Provisionar infraestrutura via workflow
- **Dependabot** — Atualizar dependências automaticamente
- **SAST/DAST** — Testes de segurança automatizados (Snyk, Trivy)
- **Deploy no Railway/Render/Heroku** — Conectar com plataforma real
- **Branch protection rules** — Exigir CI verde antes de merge
- **Release drafter** — Gerar changelog automático de PRs
- **Pages** — Publicar documentação automaticamente no GitHub Pages

---

## Autor

**Walter Gonzaga**

| Canal | Link |
|-------|------|
| YouTube | [@gonzagadosdados](https://www.youtube.com/@gonzagadosdados) |
| Instagram | [@walter.codadados](https://www.instagram.com/walter.codadados) |
| LinkedIn | [walter-gonzaga](https://www.linkedin.com/in/walter-gonzaga) |
| GitHub | [Walterbiel](https://github.com/Walterbiel) |

---

> Este projeto faz parte da série **"Do Zero ao GitHub Actions"** — um guia prático para quem quer dominar CI/CD de verdade.
