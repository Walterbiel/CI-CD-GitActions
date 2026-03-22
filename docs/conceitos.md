# Conceitos Fundamentais de CI/CD

## O que é CI/CD?

CI/CD são duas práticas complementares da engenharia de software moderna:

---

## CI — Continuous Integration (Integração Contínua)

### Definição
Prática de integrar código ao repositório principal **com frequência** (várias vezes ao dia), onde cada integração é **verificada automaticamente** por build e testes.

### Problema que resolve
Antes do CI, times guardavam alterações por dias ou semanas antes de integrar. Quando finalmente integravam, surgiam conflitos e bugs difíceis de rastrear — o chamado **"integration hell"**.

### Como funciona
```
Developer → push → GitHub → CI Pipeline → Build → Testes → Notificação
```

### O que o CI verifica?
1. **Lint** — O código segue os padrões de estilo?
2. **Build** — O código compila/inicia sem erros?
3. **Testes Unitários** — Cada função funciona isoladamente?
4. **Testes de Integração** — Os componentes funcionam juntos?
5. **Cobertura de Código** — O percentual mínimo de testes foi atingido?
6. **Segurança** — Existem vulnerabilidades conhecidas nas dependências?

---

## CD — Continuous Delivery / Continuous Deployment

### Continuous Delivery (Entrega Contínua)
O código está **sempre pronto para ser deployado** em produção, mas o deploy é feito **manualmente** (um humano aperta o botão).

### Continuous Deployment (Implantação Contínua)
O deploy em produção é feito **automaticamente** após cada mudança que passa no CI. Não há intervenção humana.

### Diferença prática
| | Delivery | Deployment |
|---|---|---|
| **Staging** | Automático | Automático |
| **Produção** | Manual (aprovado) | Automático |
| **Controle** | Time tem controle | Total automação |
| **Risco** | Menor | Maior |

---

## GitHub Actions

### O que é?
Plataforma de CI/CD integrada ao GitHub que executa workflows automatizados diretamente no repositório.

### Componentes principais

#### Workflow
- Arquivo YAML em `.github/workflows/`
- Define QUANDO e O QUE executar
- Pode ter múltiplos jobs

#### Trigger (Gatilho)
Define o que ativa o workflow:
- `push` — código enviado para uma branch
- `pull_request` — PR aberto ou atualizado
- `schedule` — horário predefinido (cron)
- `workflow_dispatch` — manual pela UI
- `release` — release criada

#### Job
- Conjunto de steps que rodam em uma máquina virtual
- Por padrão, jobs rodam em PARALELO
- Use `needs` para criar dependências entre jobs

#### Step
- Uma etapa dentro de um job
- Pode usar `run` (comandos shell) ou `uses` (action)
- Steps dentro de um job rodam SEQUENCIALMENTE

#### Runner
- A máquina virtual onde o job roda
- Opções: `ubuntu-latest`, `windows-latest`, `macos-latest`
- Pode ser self-hosted (na sua infraestrutura)

#### Action
- Código reutilizável que encapsula uma tarefa comum
- Formato: `uses: dono/repositorio@versao`
- Exemplos: `actions/checkout@v4`, `actions/setup-python@v5`

---

## Contextos e Expressões

### Contextos disponíveis

```yaml
${{ github.repository }}    # "usuario/repositorio"
${{ github.ref_name }}      # nome da branch ou tag
${{ github.sha }}           # SHA completo do commit
${{ github.actor }}         # quem disparou o workflow
${{ github.event_name }}    # push, pull_request, etc.
${{ github.run_number }}    # número sequencial da execução
${{ github.run_id }}        # ID único da execução

${{ env.MINHA_VAR }}        # variável de ambiente definida no workflow
${{ secrets.MEU_SECRET }}   # secret configurado no repositório
${{ inputs.meu_input }}     # input do workflow_dispatch

${{ runner.os }}            # Linux, Windows, macOS
${{ job.status }}           # success, failure, cancelled

${{ steps.id_do_step.outputs.nome }}  # output de um step anterior
${{ needs.nome_job.outputs.nome }}    # output de um job anterior
```

### Funções úteis

```yaml
${{ hashFiles('requirements.txt') }}          # Hash do arquivo (para cache)
${{ contains(github.ref, 'main') }}           # Verifica se contém string
${{ startsWith(github.ref, 'refs/tags/v') }}  # Verifica prefixo
${{ toJson(github) }}                         # Converte para JSON
${{ fromJson('{"a": 1}').a }}                 # Lê de JSON
```

---

## Secrets

### O que são?
Variáveis criptografadas que armazenam informações sensíveis como tokens, senhas e chaves SSH.

### Como configurar
```
Repositório → Settings → Secrets and variables → Actions → New repository secret
```

### Como usar no workflow
```yaml
env:
  MINHA_CHAVE: ${{ secrets.MINHA_CHAVE_SECRETA }}
```

### Tipos
- **Repository secrets**: Disponíveis em todos os workflows do repositório
- **Environment secrets**: Disponíveis apenas para um ambiente específico
- **Organization secrets**: Compartilhados entre repositórios de uma organização

### GITHUB_TOKEN
Token automático criado pelo GitHub para cada execução. Não precisa configurar. Tem permissões limitadas ao repositório.

---

## Environments

### O que são?
Configurações de ambiente (staging, production) que permitem:
- Secrets específicos por ambiente
- Aprovação manual antes do deploy
- Histórico de deploys
- URL do ambiente

### Como configurar
```
Settings → Environments → New environment
```

### Como usar
```yaml
jobs:
  deploy:
    environment:
      name: production
      url: https://minha-app.com
```

---

## Estratégias de Cache

### Por que usar cache?
Evita baixar e instalar dependências do zero em cada execução. Pode economizar minutos por run.

### Exemplo de cache para pip (Python)
```yaml
- uses: actions/cache@v4
  with:
    path: ~/.cache/pip
    key: ${{ runner.os }}-pip-${{ hashFiles('requirements*.txt') }}
    restore-keys: |
      ${{ runner.os }}-pip-
```

### Como funciona a chave
- Se o `requirements.txt` mudar → a chave muda → cache é invalidade → instala do zero
- Se não mudar → mesma chave → usa o cache → muito mais rápido

---

## Artifacts

### O que são?
Arquivos gerados durante o workflow que ficam disponíveis para download após a execução.

### Upload
```yaml
- uses: actions/upload-artifact@v4
  with:
    name: meu-artifact
    path: dist/
    retention-days: 30
```

### Download
```yaml
- uses: actions/download-artifact@v4
  with:
    name: meu-artifact
    path: dist/
```

### Casos de uso
- Relatórios de teste
- Binários compilados
- Resultados de análise
- Logs de build

---

## Matriz de Testes

### O que é?
Permite executar o mesmo job múltiplas vezes com configurações diferentes, em paralelo.

```yaml
strategy:
  matrix:
    python-version: ["3.9", "3.10", "3.11", "3.12"]
    os: [ubuntu-latest, windows-latest]
```

Isso cria **8 jobs** (4 versões × 2 OS) rodando em paralelo.

---

## Boas Práticas Resumidas

1. **Versione as actions** — use `@v4` não `@latest`
2. **Use cache** — economiza tempo e recursos
3. **Separe CI de CD** — arquivos diferentes para clareza
4. **Secrets nunca em código** — sempre via secrets/environment
5. **Falhe rápido** — coloque verificações simples antes das complexas
6. **Use environments** — para produção sempre com aprovação
7. **Artifacts com prazo** — defina `retention-days` para não acumular lixo
8. **Nomes descritivos** — `name` nos jobs e steps melhora a leitura dos logs
9. **Evite push direto em main** — use PRs e proteja a branch
10. **Monitore os minutos** — GitHub Actions tem limites no plano gratuito
