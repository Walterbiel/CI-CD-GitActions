#!/bin/bash
# =============================================================================
# SETUP.SH — Script de Configuração do Ambiente Local
# =============================================================================
# Este script configura o ambiente de desenvolvimento local em uma linha.
#
# USO:
#   chmod +x scripts/setup.sh
#   ./scripts/setup.sh
# =============================================================================

set -e  # Para o script imediatamente se qualquer comando falhar

echo "=============================================="
echo "  Configurando ambiente de desenvolvimento    "
echo "=============================================="
echo ""

# Verifica se Python está instalado
if ! command -v python3 &> /dev/null; then
    echo "ERRO: Python 3 não encontrado. Instale Python 3.9 ou superior."
    exit 1
fi

echo "Python encontrado: $(python3 --version)"

# Cria ambiente virtual se não existir
if [ ! -d ".venv" ]; then
    echo ""
    echo "Criando ambiente virtual..."
    python3 -m venv .venv
    echo "Ambiente virtual criado em .venv/"
fi

# Ativa o ambiente virtual
echo ""
echo "Ativando ambiente virtual..."
source .venv/bin/activate

# Atualiza pip
echo ""
echo "Atualizando pip..."
pip install --upgrade pip --quiet

# Instala dependências de produção
echo ""
echo "Instalando dependências de produção..."
pip install -r requirements.txt --quiet

# Instala dependências de desenvolvimento
echo ""
echo "Instalando dependências de desenvolvimento..."
pip install -r requirements-dev.txt --quiet

# Cria pastas necessárias
mkdir -p reports

echo ""
echo "=============================================="
echo "  Ambiente configurado com sucesso!           "
echo "=============================================="
echo ""
echo "Para ativar o ambiente virtual:"
echo "  source .venv/bin/activate    (Linux/Mac)"
echo "  .venv\\Scripts\\activate       (Windows)"
echo ""
echo "Para rodar os testes:"
echo "  pytest tests/ -v"
echo ""
echo "Para rodar a API:"
echo "  python -m src.app.main"
echo ""
