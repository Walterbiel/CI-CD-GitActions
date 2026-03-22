# =============================================================================
# MAIN.PY — API Flask da Calculadora
# =============================================================================
# Este arquivo cria uma API REST usando Flask que expõe as operações
# da Calculadora via endpoints HTTP.
#
# Por que uma API em vez de só a classe?
#   - Demonstra um cenário mais realista de CI/CD
#   - Permite testes de integração (não só unitários)
#   - Mostra como testar endpoints HTTP no GitHub Actions
#
# ENDPOINTS DISPONÍVEIS:
#   GET  /health          → Health check da aplicação
#   GET  /info            → Informações da API
#   POST /calcular/somar  → Soma dois números
#   POST /calcular/subtrair   → Subtração
#   POST /calcular/multiplicar → Multiplicação
#   POST /calcular/dividir    → Divisão
#   POST /calcular/potencia   → Potência
#   POST /calcular/raiz       → Raiz quadrada
#   POST /calcular/media      → Média de uma lista
# =============================================================================

# Flask: microframework web para Python
from flask import Flask, jsonify, request

# Importa nossa classe de negócio
from src.app.calculadora import Calculadora

# =============================================================================
# INICIALIZAÇÃO DA APLICAÇÃO
# =============================================================================

# Cria a instância do Flask. __name__ diz ao Flask onde está o módulo raiz.
app = Flask(__name__)

# Instância única da calculadora (simples, não tem estado para compartilhar)
calculadora = Calculadora()


# =============================================================================
# FUNÇÃO AUXILIAR
# =============================================================================

def resposta_erro(mensagem: str, codigo: int = 400) -> tuple:
    """
    Cria uma resposta de erro padronizada.

    Args:
        mensagem: Descrição do erro
        codigo: Código HTTP (400 = Bad Request, 422 = Unprocessable Entity, etc.)

    Returns:
        Tupla (Response, int) que o Flask interpreta como resposta HTTP
    """
    return jsonify({
        "sucesso": False,
        "erro": mensagem
    }), codigo


def resposta_sucesso(resultado: float, operacao: str) -> tuple:
    """
    Cria uma resposta de sucesso padronizada.

    Args:
        resultado: O valor calculado
        operacao: Nome da operação realizada

    Returns:
        Tupla (Response, int) com status 200
    """
    return jsonify({
        "sucesso": True,
        "operacao": operacao,
        "resultado": resultado
    }), 200


# =============================================================================
# ENDPOINTS DE SISTEMA
# =============================================================================

@app.route("/health", methods=["GET"])
def health_check():
    """
    Health check da aplicação.

    Usado pelo CI/CD para verificar se a aplicação subiu corretamente.
    Em produção, esse endpoint seria verificado pelo load balancer e
    orquestradores como Kubernetes.

    Returns:
        200 OK com status "healthy"
    """
    return jsonify({
        "status": "healthy",
        "servico": "calculadora-api",
        "versao": "1.0.0"
    }), 200


@app.route("/info", methods=["GET"])
def info():
    """
    Retorna informações sobre a API e seus endpoints disponíveis.

    Returns:
        200 OK com descrição dos endpoints
    """
    return jsonify({
        "nome": "Calculadora API",
        "descricao": "API de exemplo para demonstração de CI/CD com GitHub Actions",
        "versao": "1.0.0",
        "endpoints": [
            "POST /calcular/somar",
            "POST /calcular/subtrair",
            "POST /calcular/multiplicar",
            "POST /calcular/dividir",
            "POST /calcular/potencia",
            "POST /calcular/raiz",
            "POST /calcular/media"
        ]
    }), 200


# =============================================================================
# ENDPOINTS DE CÁLCULO
# =============================================================================

@app.route("/calcular/somar", methods=["POST"])
def rota_somar():
    """
    Soma dois números.

    Body JSON esperado:
        {"a": 10, "b": 5}

    Returns:
        {"sucesso": true, "operacao": "soma", "resultado": 15}
    """
    # Pega o corpo da requisição como JSON
    dados = request.get_json()

    # Valida se os dados foram enviados
    if not dados:
        return resposta_erro("Corpo da requisição vazio. Envie JSON com 'a' e 'b'.")

    # Valida se os campos obrigatórios estão presentes
    if "a" not in dados or "b" not in dados:
        return resposta_erro("Campos 'a' e 'b' são obrigatórios.")

    try:
        resultado = calculadora.somar(dados["a"], dados["b"])
        return resposta_sucesso(resultado, "soma")
    except TypeError:
        return resposta_erro("Os valores 'a' e 'b' devem ser numéricos.")


@app.route("/calcular/subtrair", methods=["POST"])
def rota_subtrair():
    """Subtrai b de a."""
    dados = request.get_json()

    if not dados or "a" not in dados or "b" not in dados:
        return resposta_erro("Campos 'a' e 'b' são obrigatórios.")

    try:
        resultado = calculadora.subtrair(dados["a"], dados["b"])
        return resposta_sucesso(resultado, "subtração")
    except TypeError:
        return resposta_erro("Os valores devem ser numéricos.")


@app.route("/calcular/multiplicar", methods=["POST"])
def rota_multiplicar():
    """Multiplica a por b."""
    dados = request.get_json()

    if not dados or "a" not in dados or "b" not in dados:
        return resposta_erro("Campos 'a' e 'b' são obrigatórios.")

    try:
        resultado = calculadora.multiplicar(dados["a"], dados["b"])
        return resposta_sucesso(resultado, "multiplicação")
    except TypeError:
        return resposta_erro("Os valores devem ser numéricos.")


@app.route("/calcular/dividir", methods=["POST"])
def rota_dividir():
    """
    Divide a por b.
    Retorna 422 se b for zero.
    """
    dados = request.get_json()

    if not dados or "a" not in dados or "b" not in dados:
        return resposta_erro("Campos 'a' e 'b' são obrigatórios.")

    try:
        resultado = calculadora.dividir(dados["a"], dados["b"])
        return resposta_sucesso(resultado, "divisão")
    except ValueError as e:
        # 422 Unprocessable Entity = requisição válida mas com dados problemáticos
        return resposta_erro(str(e), 422)
    except TypeError:
        return resposta_erro("Os valores devem ser numéricos.")


@app.route("/calcular/potencia", methods=["POST"])
def rota_potencia():
    """Calcula base elevado ao expoente."""
    dados = request.get_json()

    if not dados or "base" not in dados or "expoente" not in dados:
        return resposta_erro("Campos 'base' e 'expoente' são obrigatórios.")

    try:
        resultado = calculadora.potencia(dados["base"], dados["expoente"])
        return resposta_sucesso(resultado, "potência")
    except TypeError:
        return resposta_erro("Os valores devem ser numéricos.")


@app.route("/calcular/raiz", methods=["POST"])
def rota_raiz():
    """
    Calcula a raiz quadrada.
    Retorna 422 se o número for negativo.
    """
    dados = request.get_json()

    if not dados or "numero" not in dados:
        return resposta_erro("Campo 'numero' é obrigatório.")

    try:
        resultado = calculadora.raiz_quadrada(dados["numero"])
        return resposta_sucesso(resultado, "raiz quadrada")
    except ValueError as e:
        return resposta_erro(str(e), 422)
    except TypeError:
        return resposta_erro("O valor deve ser numérico.")


@app.route("/calcular/media", methods=["POST"])
def rota_media():
    """
    Calcula a média de uma lista de números.

    Body JSON esperado:
        {"numeros": [10, 20, 30, 40]}
    """
    dados = request.get_json()

    if not dados or "numeros" not in dados:
        return resposta_erro("Campo 'numeros' (lista) é obrigatório.")

    if not isinstance(dados["numeros"], list):
        return resposta_erro("O campo 'numeros' deve ser uma lista.")

    try:
        resultado = calculadora.media(dados["numeros"])
        return resposta_sucesso(resultado, "média aritmética")
    except ValueError as e:
        return resposta_erro(str(e), 422)
    except TypeError:
        return resposta_erro("Todos os valores da lista devem ser numéricos.")


# =============================================================================
# PONTO DE ENTRADA
# =============================================================================

if __name__ == "__main__":
    # "debug=True" ativa o reloader automático e mensagens de erro detalhadas.
    # NUNCA usar debug=True em produção!
    # Em produção, use um servidor WSGI como Gunicorn ou uWSGI.
    app.run(
        host="0.0.0.0",   # Aceita conexões de qualquer IP
        port=5000,         # Porta padrão do Flask
        debug=True         # Apenas para desenvolvimento local
    )
