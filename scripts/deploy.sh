#!/bin/bash
# =============================================================================
# DEPLOY.SH — Script de Deploy Simulado
# =============================================================================
# Este script simula as etapas de um deploy real.
# Em um projeto real, substituiria os comandos de simulação por comandos
# reais de deploy (SSH, kubectl, AWS CLI, etc.)
#
# USO:
#   ./scripts/deploy.sh staging v1.2.3
#   ./scripts/deploy.sh producao v1.2.3
# =============================================================================

set -e

# Recebe argumentos
AMBIENTE=${1:-"staging"}
VERSAO=${2:-"latest"}

echo "=============================================="
echo "  DEPLOY — $AMBIENTE — Versão: $VERSAO        "
echo "=============================================="
echo ""

# Validação do ambiente
if [[ "$AMBIENTE" != "staging" && "$AMBIENTE" != "producao" && "$AMBIENTE" != "homologacao" ]]; then
    echo "ERRO: Ambiente inválido: '$AMBIENTE'"
    echo "Ambientes válidos: staging, producao, homologacao"
    exit 1
fi

echo "1/5 Verificando pré-requisitos..."
command -v python3 &> /dev/null || { echo "ERRO: Python não encontrado"; exit 1; }
echo "     OK — Python encontrado"

echo "2/5 Executando testes..."
python3 -m pytest tests/ -q --tb=short
echo "     OK — Testes passaram"

echo "3/5 Preparando artefatos..."
mkdir -p dist
cp -r src/ dist/
cp requirements.txt dist/
echo "     OK — Artefatos preparados"

echo "4/5 Fazendo deploy para $AMBIENTE..."
# Em produção real, aqui seria:
#   scp -r dist/ user@$AMBIENTE.servidor.com:/app/
#   ssh user@$AMBIENTE.servidor.com "cd /app && pip install -r requirements.txt && systemctl restart minha-app"
sleep 1
echo "     OK — Deploy realizado"

echo "5/5 Verificando health check..."
# Em produção real:
#   curl -f https://$AMBIENTE.minha-app.com/health || exit 1
echo "     OK — Aplicação respondendo"

echo ""
echo "=============================================="
echo "  DEPLOY CONCLUÍDO COM SUCESSO!               "
echo "  Ambiente: $AMBIENTE"
echo "  Versão: $VERSAO"
echo "  Data: $(date '+%d/%m/%Y %H:%M')"
echo "=============================================="
