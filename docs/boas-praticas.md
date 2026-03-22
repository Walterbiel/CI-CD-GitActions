# Boas Práticas de CI/CD com GitHub Actions

## 1. Segurança

### Nunca exponha secrets em logs
```yaml
# ERRADO — expõe o valor do secret no log
- run: echo "${{ secrets.API_KEY }}"

# CERTO — atribua a env var e não faça echo diretamente
- run: echo "Usando a chave de API..."
  env:
    API_KEY: ${{ secrets.API_KEY }}
```

### Sempre versione as actions usadas
```yaml
# ERRADO — usa "latest", pode mudar e quebrar seu workflow
- uses: actions/checkout@latest
- uses: actions/checkout@main

# CERTO — versão fixada, comportamento previsível
- uses: actions/checkout@v4
- uses: actions/setup-python@v5
```

### Use o princípio do menor privilégio para permissões
```yaml
# ERRADO — permissão total sem necessidade
permissions: write-all

# CERTO — apenas o que é necessário
permissions:
  contents: read
  pull-requests: write
```

---

## 2. Performance

### Use cache para dependências
```yaml
# Cache do pip para Python
- uses: actions/cache@v4
  with:
    path: ~/.cache/pip
    key: ${{ runner.os }}-pip-${{ hashFiles('requirements*.txt') }}
    restore-keys: ${{ runner.os }}-pip-
```

### Ordene steps do mais rápido para o mais lento
```yaml
# RUIM — roda testes pesados antes de verificações rápidas
steps:
  - name: Executar testes de integração (lento)
  - name: Verificar lint (rápido)

# BOM — falha rápido em verificações simples
steps:
  - name: Verificar lint (rápido)        # Se falhar, não roda os testes
  - name: Executar testes unitários
  - name: Executar testes de integração  # O mais lento por último
```

### Use fail-fast: false apenas quando necessário
```yaml
strategy:
  fail-fast: true   # padrão: cancela outros jobs da matriz ao primeiro erro
  # fail-fast: false  # use apenas para ver todos os resultados (mais lento)
```

---

## 3. Organização

### Separe responsabilidades em arquivos diferentes
```
.github/workflows/
  ci.yml          → validação de código (lint + testes)
  cd-staging.yml  → deploy para staging
  cd-prod.yml     → deploy para produção
  scheduled.yml   → tarefas agendadas
```

### Dê nomes descritivos a tudo
```yaml
# RUIM
jobs:
  job1:
    steps:
      - run: pip install -r requirements.txt

# BOM
jobs:
  executar-testes:
    name: Executar Testes Unitários
    steps:
      - name: Instalar dependências do projeto
        run: pip install -r requirements.txt
```

### Use variáveis de ambiente para valores repetidos
```yaml
env:
  PYTHON_VERSION: "3.11"
  NODE_VERSION: "20"

jobs:
  build:
    steps:
      - uses: actions/setup-python@v5
        with:
          python-version: ${{ env.PYTHON_VERSION }}  # reutilizando
```

---

## 4. Confiabilidade

### Sempre teste antes de deployar
```yaml
jobs:
  testes:
    ...
  deploy:
    needs: testes   # NUNCA deploye sem passar nos testes
```

### Use environments com aprovação para produção
```yaml
jobs:
  deploy-producao:
    environment:
      name: production  # Configurar reviewers em Settings → Environments
```

### Implemente estratégia de rollback
```yaml
jobs:
  deploy:
    ...
  rollback:
    needs: deploy
    if: failure()   # Só roda se o deploy falhar
    steps:
      - name: Reverter para versão anterior
        run: ./scripts/rollback.sh
```

### Use concurrency para evitar deploys simultâneos
```yaml
concurrency:
  group: deploy-producao
  cancel-in-progress: true   # cancela o anterior se um novo começar
```

---

## 5. Manutenibilidade

### Documente seus workflows com comentários
```yaml
# Por que estamos usando ubuntu-latest aqui e não windows?
# R: Este step usa comandos bash que não funcionam no Windows.
runs-on: ubuntu-latest
```

### Use workflows reutilizáveis para lógica compartilhada
```yaml
# Em vez de duplicar em vários arquivos:
jobs:
  deploy:
    uses: ./.github/workflows/deploy-padrao.yml
    with:
      ambiente: staging
```

### Defina timeout para evitar jobs travados
```yaml
jobs:
  testes:
    timeout-minutes: 30   # Falha automaticamente se demorar mais de 30 min
```

---

## 6. Branches e Proteções

### Configure branch protection em `main`
```
Settings → Branches → Add rule:
  ✅ Require status checks to pass before merging
  ✅ Require branches to be up to date before merging
  ✅ Require pull request reviews before merging
  ✅ Restrict who can push to matching branches
```

### Estratégia de branches recomendada
```
main         ← produção, protegida, requer aprovação
develop      ← integração, deploys automáticos para staging
feature/*    ← funcionalidades, criadas a partir de develop
hotfix/*     ← correções urgentes, direto para main
```

---

## 7. Monitoramento

### Verifique os minutos usados
GitHub Actions tem limites por mês:
- Free: 2.000 minutos/mês (Linux), 500 (Windows)
- Acesse: Settings → Billing → Actions

### Crie badges de status no README
```markdown
![CI](https://github.com/usuario/repo/workflows/02%20-%20CI%20Python/badge.svg)
```

### Configure notificações
GitHub pode notificar por email quando workflows falham:
- Settings → Notifications → GitHub Actions
