# =============================================================================
# TEST_CALCULADORA.PY — Testes Unitários da Calculadora
# =============================================================================
# Testes unitários verificam UNIDADES individuais de código de forma isolada.
# Cada teste verifica uma função ou comportamento específico.
#
# Por que escrever testes?
#   - Garantem que o código faz o que deveria fazer
#   - Detectam regressões (bugs introduzidos por novas mudanças)
#   - Documentam o comportamento esperado
#   - Dão confiança para refatorar código
#   - São a base do CI — sem testes, CI não tem como validar nada
#
# FRAMEWORK: pytest
#   - Mais popular que unittest para Python moderno
#   - Sintaxe simples e legível
#   - Boas mensagens de erro
#   - Suporte a fixtures, parametrize, markers
#
# PARA RODAR LOCALMENTE:
#   pytest tests/test_calculadora.py -v
#   pytest tests/test_calculadora.py -v --cov=src
# =============================================================================

# Importa o pytest para usar fixtures, marks e utilitários
import pytest

# Importa a classe que vamos testar
from src.app.calculadora import Calculadora


# =============================================================================
# FIXTURES
# Uma "fixture" é uma função que prepara o ambiente para os testes.
# O decorator @pytest.fixture marca a função como fixture.
# Quando um teste recebe o nome da fixture como parâmetro, o pytest
# a executa automaticamente antes do teste.
# =============================================================================

@pytest.fixture
def calc():
    """
    Fixture que cria uma instância limpa da Calculadora para cada teste.

    Por que usar fixture?
      - Evita repetir "calc = Calculadora()" em cada teste
      - Garante que cada teste começa com um objeto fresco (sem estado anterior)
      - Facilita alterar a inicialização em um único lugar

    Como usar em um teste:
        def test_algo(calc):  # "calc" injeta automaticamente esta fixture
            resultado = calc.somar(1, 2)
    """
    return Calculadora()


# =============================================================================
# TESTES DE SOMA
# =============================================================================

class TestSomar:
    """
    Agrupa todos os testes da função somar().

    Organizar testes em classes por funcionalidade torna o código mais legível
    e os resultados no terminal mais organizados.
    """

    def test_somar_positivos(self, calc):
        """Testa a soma de dois números positivos."""
        resultado = calc.somar(3, 4)
        # "assert" verifica se a condição é verdadeira.
        # Se for falsa, o teste falha com uma mensagem clara.
        assert resultado == 7

    def test_somar_negativos(self, calc):
        """Testa a soma de dois números negativos."""
        resultado = calc.somar(-3, -4)
        assert resultado == -7

    def test_somar_positivo_e_negativo(self, calc):
        """Testa a soma de um positivo com um negativo."""
        resultado = calc.somar(10, -3)
        assert resultado == 7

    def test_somar_com_zero(self, calc):
        """Qualquer número somado a zero deve retornar o próprio número."""
        assert calc.somar(5, 0) == 5
        assert calc.somar(0, 5) == 5
        assert calc.somar(0, 0) == 0

    def test_somar_decimais(self, calc):
        """Testa a soma com números decimais (float)."""
        resultado = calc.somar(1.5, 2.5)
        assert resultado == 4.0

    def test_somar_grandes_numeros(self, calc):
        """Verifica comportamento com números muito grandes."""
        resultado = calc.somar(1_000_000, 2_000_000)
        assert resultado == 3_000_000


# =============================================================================
# TESTES DE SUBTRAÇÃO
# =============================================================================

class TestSubtrair:

    def test_subtrair_basico(self, calc):
        assert calc.subtrair(10, 3) == 7

    def test_subtrair_resultado_negativo(self, calc):
        """Subtração pode resultar em negativo."""
        assert calc.subtrair(3, 10) == -7

    def test_subtrair_mesmo_numero(self, calc):
        """Número menos ele mesmo deve ser zero."""
        assert calc.subtrair(5, 5) == 0

    def test_subtrair_com_zero(self, calc):
        assert calc.subtrair(8, 0) == 8

    def test_subtrair_decimais(self, calc):
        resultado = calc.subtrair(5.5, 2.0)
        assert resultado == 3.5


# =============================================================================
# TESTES DE MULTIPLICAÇÃO
# =============================================================================

class TestMultiplicar:

    def test_multiplicar_positivos(self, calc):
        assert calc.multiplicar(4, 5) == 20

    def test_multiplicar_por_zero(self, calc):
        """Qualquer número multiplicado por zero é zero."""
        assert calc.multiplicar(100, 0) == 0
        assert calc.multiplicar(0, 100) == 0

    def test_multiplicar_por_um(self, calc):
        """Qualquer número multiplicado por 1 é ele mesmo."""
        assert calc.multiplicar(7, 1) == 7

    def test_multiplicar_negativos(self, calc):
        """Negativo * negativo = positivo."""
        assert calc.multiplicar(-3, -4) == 12

    def test_multiplicar_positivo_negativo(self, calc):
        """Positivo * negativo = negativo."""
        assert calc.multiplicar(5, -2) == -10

    def test_multiplicar_decimais(self, calc):
        resultado = calc.multiplicar(2.5, 4)
        assert resultado == 10.0


# =============================================================================
# TESTES DE DIVISÃO
# =============================================================================

class TestDividir:

    def test_dividir_basico(self, calc):
        assert calc.dividir(10, 2) == 5.0

    def test_dividir_resultado_decimal(self, calc):
        resultado = calc.dividir(7, 2)
        assert resultado == 3.5

    def test_dividir_por_um(self, calc):
        """Dividir por 1 retorna o próprio número."""
        assert calc.dividir(15, 1) == 15.0

    def test_dividir_negativos(self, calc):
        """Divisão com negativos segue regras de sinal."""
        assert calc.dividir(-10, 2) == -5.0
        assert calc.dividir(-10, -2) == 5.0

    def test_dividir_por_zero_levanta_excecao(self, calc):
        """
        Testa que dividir por zero levanta um ValueError.

        "pytest.raises(ValueError)" é um gerenciador de contexto que
        ESPERA que a exceção seja lançada. Se não for, o teste FALHA.
        Isso permite testar comportamentos de erro de forma segura.
        """
        with pytest.raises(ValueError) as info_excecao:
            calc.dividir(10, 0)

        # Verifica também a mensagem de erro
        assert "zero" in str(info_excecao.value).lower()

    def test_dividir_zero_por_numero(self, calc):
        """Zero dividido por qualquer número é zero."""
        assert calc.dividir(0, 5) == 0.0


# =============================================================================
# TESTES DE POTÊNCIA
# =============================================================================

class TestPotencia:

    def test_potencia_basica(self, calc):
        assert calc.potencia(2, 10) == 1024

    def test_potencia_zero(self, calc):
        """Qualquer número elevado a 0 é 1."""
        assert calc.potencia(5, 0) == 1
        assert calc.potencia(100, 0) == 1

    def test_potencia_um(self, calc):
        """Qualquer número elevado a 1 é ele mesmo."""
        assert calc.potencia(7, 1) == 7

    def test_potencia_negativa(self, calc):
        """Expoente negativo resulta em fração."""
        resultado = calc.potencia(2, -1)
        assert resultado == 0.5

    def test_potencia_fracionaria(self, calc):
        """Expoente 0.5 é equivalente a raiz quadrada."""
        resultado = calc.potencia(9, 0.5)
        assert resultado == 3.0


# =============================================================================
# TESTES DE RAIZ QUADRADA
# =============================================================================

class TestRaizQuadrada:

    def test_raiz_quadrada_basica(self, calc):
        assert calc.raiz_quadrada(16) == 4.0
        assert calc.raiz_quadrada(25) == 5.0
        assert calc.raiz_quadrada(100) == 10.0

    def test_raiz_de_zero(self, calc):
        assert calc.raiz_quadrada(0) == 0.0

    def test_raiz_de_um(self, calc):
        assert calc.raiz_quadrada(1) == 1.0

    def test_raiz_numero_negativo_levanta_excecao(self, calc):
        """Raiz quadrada de negativo é indefinida nos reais."""
        with pytest.raises(ValueError) as info_excecao:
            calc.raiz_quadrada(-9)
        assert "negativo" in str(info_excecao.value).lower()

    def test_raiz_decimal(self, calc):
        resultado = calc.raiz_quadrada(2.25)
        assert resultado == 1.5


# =============================================================================
# TESTES COM PARAMETRIZE
# @pytest.mark.parametrize permite rodar o MESMO teste com múltiplos valores.
# Muito mais eficiente do que duplicar testes manualmente.
# =============================================================================

class TestParametrize:

    @pytest.mark.parametrize("a, b, esperado", [
        # (a, b, resultado_esperado)
        (1, 1, 2),
        (0, 0, 0),
        (-1, 1, 0),
        (100, 200, 300),
        (1.5, 2.5, 4.0),
        (-5, -5, -10),
    ])
    def test_somar_parametrizado(self, calc, a, b, esperado):
        """
        Testa a soma com múltiplas combinações de valores.

        Este teste vai rodar 6 vezes, uma para cada tupla acima.
        Na saída do pytest, aparece como:
            test_somar_parametrizado[1-1-2]
            test_somar_parametrizado[0-0-0]
            etc.
        """
        assert calc.somar(a, b) == esperado

    @pytest.mark.parametrize("numero, esperado", [
        (0, 0.0),
        (1, 1.0),
        (4, 2.0),
        (9, 3.0),
        (16, 4.0),
        (100, 10.0),
    ])
    def test_raiz_parametrizada(self, calc, numero, esperado):
        """Testa a raiz quadrada com múltiplos valores esperados."""
        assert calc.raiz_quadrada(numero) == esperado


# =============================================================================
# TESTES DE PORCENTAGEM
# =============================================================================

class TestPorcentagem:

    def test_porcentagem_dez_por_cento(self, calc):
        resultado = calc.porcentagem(200, 10)
        assert resultado == 20.0

    def test_porcentagem_cem_por_cento(self, calc):
        """100% de qualquer valor é o próprio valor."""
        resultado = calc.porcentagem(350, 100)
        assert resultado == 350.0

    def test_porcentagem_zero(self, calc):
        """0% de qualquer valor é zero."""
        resultado = calc.porcentagem(1000, 0)
        assert resultado == 0.0


# =============================================================================
# TESTES DE MÉDIA
# =============================================================================

class TestMedia:

    def test_media_basica(self, calc):
        resultado = calc.media([10, 20, 30])
        assert resultado == 20.0

    def test_media_lista_unitaria(self, calc):
        """Média de uma lista com um elemento é o próprio elemento."""
        assert calc.media([42]) == 42.0

    def test_media_lista_vazia_levanta_excecao(self, calc):
        """Média de lista vazia não é definida."""
        with pytest.raises(ValueError):
            calc.media([])

    def test_media_negativos(self, calc):
        resultado = calc.media([-10, 0, 10])
        assert resultado == 0.0

    def test_media_decimais(self, calc):
        resultado = calc.media([1.0, 2.0, 3.0])
        assert resultado == 2.0
