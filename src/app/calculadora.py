# =============================================================================
# CALCULADORA.PY
# =============================================================================
# Módulo principal da lógica de negócio — a Calculadora.
#
# Este arquivo foi criado para ser o ALVO dos testes automatizados no CI.
# O objetivo é demonstrar como testes + CI trabalham juntos:
#
#   1. Desenvolvedor escreve código (este arquivo)
#   2. Desenvolvedor escreve testes (tests/test_calculadora.py)
#   3. No push, o GitHub Actions executa os testes automaticamente
#   4. Se os testes passarem, o código está "integrado" com segurança
# =============================================================================


class Calculadora:
    """
    Classe que representa uma calculadora com operações matemáticas básicas.

    Esta classe é simples por design — o objetivo é focar nos conceitos
    de CI/CD, não na complexidade da aplicação em si.

    Uso:
        calc = Calculadora()
        resultado = calc.somar(5, 3)  # retorna 8
    """

    def somar(self, a: float, b: float) -> float:
        """
        Soma dois números.

        Args:
            a: Primeiro número
            b: Segundo número

        Returns:
            float: A soma de a + b

        Exemplo:
            >>> calc.somar(3, 4)
            7
        """
        return a + b

    def subtrair(self, a: float, b: float) -> float:
        """
        Subtrai o segundo número do primeiro.

        Args:
            a: Número base (minuendo)
            b: Número a subtrair (subtraendo)

        Returns:
            float: O resultado de a - b

        Exemplo:
            >>> calc.subtrair(10, 3)
            7
        """
        return a - b

    def multiplicar(self, a: float, b: float) -> float:
        """
        Multiplica dois números.

        Args:
            a: Primeiro fator
            b: Segundo fator

        Returns:
            float: O produto de a * b

        Exemplo:
            >>> calc.multiplicar(4, 5)
            20
        """
        return a * b

    def dividir(self, a: float, b: float) -> float:
        """
        Divide o primeiro número pelo segundo.

        Args:
            a: Dividendo (numerador)
            b: Divisor (denominador)

        Returns:
            float: O resultado de a / b

        Raises:
            ValueError: Se b for zero (divisão por zero é indefinida)

        Exemplo:
            >>> calc.dividir(10, 2)
            5.0
        """
        # Validação explícita para dar uma mensagem de erro clara.
        # Sem isso, Python levantaria um ZeroDivisionError menos informativo.
        if b == 0:
            raise ValueError("Não é possível dividir por zero!")

        return a / b

    def potencia(self, base: float, expoente: float) -> float:
        """
        Calcula a potência de um número.

        Args:
            base: A base da potência
            expoente: O expoente (pode ser negativo ou fracionário)

        Returns:
            float: O resultado de base ** expoente

        Exemplo:
            >>> calc.potencia(2, 10)
            1024
        """
        return base ** expoente

    def raiz_quadrada(self, numero: float) -> float:
        """
        Calcula a raiz quadrada de um número.

        Args:
            numero: O número para calcular a raiz (deve ser >= 0)

        Returns:
            float: A raiz quadrada do número

        Raises:
            ValueError: Se o número for negativo

        Exemplo:
            >>> calc.raiz_quadrada(16)
            4.0
        """
        if numero < 0:
            raise ValueError("Não é possível calcular raiz quadrada de número negativo!")

        # ** 0.5 é equivalente a sqrt(), mas sem precisar importar math
        return numero ** 0.5

    def porcentagem(self, valor: float, percentual: float) -> float:
        """
        Calcula a porcentagem de um valor.

        Args:
            valor: O valor base
            percentual: O percentual a calcular (ex: 10 para 10%)

        Returns:
            float: O valor correspondente ao percentual

        Exemplo:
            >>> calc.porcentagem(200, 15)
            30.0  # 15% de 200
        """
        return (valor * percentual) / 100

    def media(self, numeros: list) -> float:
        """
        Calcula a média aritmética de uma lista de números.

        Args:
            numeros: Lista de números para calcular a média

        Returns:
            float: A média aritmética

        Raises:
            ValueError: Se a lista estiver vazia

        Exemplo:
            >>> calc.media([10, 20, 30])
            20.0
        """
        if not numeros:
            raise ValueError("Não é possível calcular a média de uma lista vazia!")

        # sum() soma todos os elementos, len() conta quantos são
        return sum(numeros) / len(numeros)
