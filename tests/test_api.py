# =============================================================================
# TEST_API.PY — Testes de Integração da API Flask
# =============================================================================
# Testes de integração verificam como os COMPONENTES funcionam JUNTOS.
# Diferente dos testes unitários, aqui testamos a API completa:
#   - O endpoint recebe a requisição HTTP?
#   - O JSON é parseado corretamente?
#   - A resposta tem o formato certo?
#   - Os códigos de status HTTP estão corretos?
#   - Os erros são tratados e retornados adequadamente?
#
# O Flask tem um "test client" embutido que simula chamadas HTTP
# sem precisar de um servidor real rodando.
#
# PARA RODAR LOCALMENTE:
#   pytest tests/test_api.py -v
# =============================================================================

import json
import pytest

# Importa o app Flask para criar o cliente de teste
from src.app.main import app


# =============================================================================
# FIXTURES DE API
# =============================================================================

@pytest.fixture
def cliente():
    """
    Fixture que cria um cliente de teste do Flask.

    O "test client" simula requisições HTTP sem precisar de um servidor real.
    É equivalente a usar curl ou Postman, mas programaticamente.

    "testing=True" ativa o modo de teste do Flask, que:
      - Propaga exceções em vez de retornar 500
      - Desativa o catching automático de erros
    """
    app.config["TESTING"] = True

    # O "with" garante que o contexto do app é criado e destruído corretamente
    with app.test_client() as cliente:
        yield cliente   # "yield" retorna o cliente para o teste usar


# =============================================================================
# HELPER PARA REQUISIÇÕES
# =============================================================================

def post_json(cliente, url: str, dados: dict):
    """
    Helper que simplifica o envio de requisições POST com JSON.

    Args:
        cliente: O test client do Flask
        url: O endpoint a chamar
        dados: O dicionário que será convertido para JSON

    Returns:
        A resposta da requisição
    """
    return cliente.post(
        url,
        data=json.dumps(dados),         # Converte dict para string JSON
        content_type="application/json"  # Define o Content-Type correto
    )


# =============================================================================
# TESTES DE HEALTH CHECK E INFO
# =============================================================================

class TestEndpointsSistema:

    def test_health_check_retorna_200(self, cliente):
        """O health check deve retornar status 200."""
        resposta = cliente.get("/health")
        assert resposta.status_code == 200

    def test_health_check_retorna_status_healthy(self, cliente):
        """O health check deve informar que o sistema está saudável."""
        resposta = cliente.get("/health")
        dados = json.loads(resposta.data)   # Converte JSON para dict Python
        assert dados["status"] == "healthy"

    def test_info_retorna_200(self, cliente):
        resposta = cliente.get("/info")
        assert resposta.status_code == 200

    def test_info_tem_endpoints_listados(self, cliente):
        resposta = cliente.get("/info")
        dados = json.loads(resposta.data)
        assert "endpoints" in dados
        assert len(dados["endpoints"]) > 0


# =============================================================================
# TESTES DE SOMA
# =============================================================================

class TestEndpointSomar:

    def test_somar_retorna_200(self, cliente):
        """Soma válida deve retornar 200 OK."""
        resposta = post_json(cliente, "/calcular/somar", {"a": 3, "b": 4})
        assert resposta.status_code == 200

    def test_somar_resultado_correto(self, cliente):
        """Verifica se o resultado da soma está correto."""
        resposta = post_json(cliente, "/calcular/somar", {"a": 10, "b": 5})
        dados = json.loads(resposta.data)
        assert dados["sucesso"] == True
        assert dados["resultado"] == 15

    def test_somar_sem_campos_retorna_400(self, cliente):
        """Requisição sem os campos obrigatórios deve retornar 400."""
        resposta = post_json(cliente, "/calcular/somar", {"x": 3})
        assert resposta.status_code == 400

    def test_somar_body_vazio_retorna_400(self, cliente):
        """Requisição sem body deve retornar 400."""
        resposta = cliente.post("/calcular/somar")
        assert resposta.status_code == 400

    def test_somar_retorna_campo_operacao(self, cliente):
        """A resposta deve incluir o campo 'operacao'."""
        resposta = post_json(cliente, "/calcular/somar", {"a": 1, "b": 2})
        dados = json.loads(resposta.data)
        assert "operacao" in dados

    def test_somar_negativos(self, cliente):
        resposta = post_json(cliente, "/calcular/somar", {"a": -5, "b": -3})
        dados = json.loads(resposta.data)
        assert dados["resultado"] == -8

    def test_somar_decimais(self, cliente):
        resposta = post_json(cliente, "/calcular/somar", {"a": 1.5, "b": 2.5})
        dados = json.loads(resposta.data)
        assert dados["resultado"] == 4.0


# =============================================================================
# TESTES DE SUBTRAÇÃO
# =============================================================================

class TestEndpointSubtrair:

    def test_subtrair_retorna_200(self, cliente):
        resposta = post_json(cliente, "/calcular/subtrair", {"a": 10, "b": 3})
        assert resposta.status_code == 200

    def test_subtrair_resultado_correto(self, cliente):
        resposta = post_json(cliente, "/calcular/subtrair", {"a": 10, "b": 3})
        dados = json.loads(resposta.data)
        assert dados["resultado"] == 7

    def test_subtrair_sem_campos_retorna_400(self, cliente):
        resposta = post_json(cliente, "/calcular/subtrair", {})
        assert resposta.status_code == 400


# =============================================================================
# TESTES DE MULTIPLICAÇÃO
# =============================================================================

class TestEndpointMultiplicar:

    def test_multiplicar_retorna_200(self, cliente):
        resposta = post_json(cliente, "/calcular/multiplicar", {"a": 4, "b": 5})
        assert resposta.status_code == 200

    def test_multiplicar_resultado_correto(self, cliente):
        resposta = post_json(cliente, "/calcular/multiplicar", {"a": 4, "b": 5})
        dados = json.loads(resposta.data)
        assert dados["resultado"] == 20

    def test_multiplicar_por_zero(self, cliente):
        resposta = post_json(cliente, "/calcular/multiplicar", {"a": 100, "b": 0})
        dados = json.loads(resposta.data)
        assert dados["resultado"] == 0


# =============================================================================
# TESTES DE DIVISÃO
# =============================================================================

class TestEndpointDividir:

    def test_dividir_retorna_200(self, cliente):
        resposta = post_json(cliente, "/calcular/dividir", {"a": 10, "b": 2})
        assert resposta.status_code == 200

    def test_dividir_resultado_correto(self, cliente):
        resposta = post_json(cliente, "/calcular/dividir", {"a": 10, "b": 2})
        dados = json.loads(resposta.data)
        assert dados["resultado"] == 5.0

    def test_dividir_por_zero_retorna_422(self, cliente):
        """
        Divisão por zero deve retornar 422 Unprocessable Entity.
        Não é 400 porque os campos estão corretos, mas os dados são inválidos.
        """
        resposta = post_json(cliente, "/calcular/dividir", {"a": 10, "b": 0})
        assert resposta.status_code == 422

    def test_dividir_por_zero_retorna_mensagem_de_erro(self, cliente):
        resposta = post_json(cliente, "/calcular/dividir", {"a": 10, "b": 0})
        dados = json.loads(resposta.data)
        assert dados["sucesso"] == False
        assert "erro" in dados

    def test_dividir_resultado_decimal(self, cliente):
        resposta = post_json(cliente, "/calcular/dividir", {"a": 7, "b": 2})
        dados = json.loads(resposta.data)
        assert dados["resultado"] == 3.5


# =============================================================================
# TESTES DE RAIZ QUADRADA
# =============================================================================

class TestEndpointRaiz:

    def test_raiz_retorna_200(self, cliente):
        resposta = post_json(cliente, "/calcular/raiz", {"numero": 16})
        assert resposta.status_code == 200

    def test_raiz_resultado_correto(self, cliente):
        resposta = post_json(cliente, "/calcular/raiz", {"numero": 25})
        dados = json.loads(resposta.data)
        assert dados["resultado"] == 5.0

    def test_raiz_negativo_retorna_422(self, cliente):
        """Raiz de negativo deve retornar 422."""
        resposta = post_json(cliente, "/calcular/raiz", {"numero": -4})
        assert resposta.status_code == 422

    def test_raiz_campo_errado_retorna_400(self, cliente):
        resposta = post_json(cliente, "/calcular/raiz", {"valor": 9})
        assert resposta.status_code == 400


# =============================================================================
# TESTES DE MÉDIA
# =============================================================================

class TestEndpointMedia:

    def test_media_retorna_200(self, cliente):
        resposta = post_json(cliente, "/calcular/media", {"numeros": [10, 20, 30]})
        assert resposta.status_code == 200

    def test_media_resultado_correto(self, cliente):
        resposta = post_json(cliente, "/calcular/media", {"numeros": [10, 20, 30]})
        dados = json.loads(resposta.data)
        assert dados["resultado"] == 20.0

    def test_media_lista_vazia_retorna_422(self, cliente):
        resposta = post_json(cliente, "/calcular/media", {"numeros": []})
        assert resposta.status_code == 422

    def test_media_nao_lista_retorna_400(self, cliente):
        """Enviar um número em vez de lista deve retornar 400."""
        resposta = post_json(cliente, "/calcular/media", {"numeros": 42})
        assert resposta.status_code == 400

    def test_media_campo_faltando_retorna_400(self, cliente):
        resposta = post_json(cliente, "/calcular/media", {})
        assert resposta.status_code == 400
