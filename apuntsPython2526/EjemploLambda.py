class EjemploLambda:
    # funciones de una sola linea
    def EjemploSumarLambda(self, num1, num2) -> int:
        sumar_lambda = lambda a, b: a + b
        return sumar_lambda(num1, num2)