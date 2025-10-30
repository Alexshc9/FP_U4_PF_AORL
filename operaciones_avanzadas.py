# ====================================================
# Nombre del algoritmo: Operaciones de una Calculadora mejorada
# Autor: Alexis Omar Ramírez López
# Fecha: 28-oct-2025
# Descripción: Emulador de calculadora (mejorada)
# Versión: 1.0
# Entorno: Python
#====================================================
"""
Módulo para operaciones matemáticas avanzadas
Puede ser expandido en el futuro
"""

import math

class CalculadoraCientifica:
    """Clase para operaciones científicas avanzadas"""
    
    @staticmethod
    def raiz_cuadrada(numero):
        if numero < 0:
            raise ValueError("No se puede calcular la raíz de un número negativo")
        return math.sqrt(numero)
    
    @staticmethod
    def factorial(numero):
        if numero < 0:
            raise ValueError("El factorial no está definido para números negativos")
        if numero == 0 or numero == 1:
            return 1
        return math.factorial(int(numero))
    
    @staticmethod
    def logaritmo(numero, base=10):
        if numero <= 0:
            raise ValueError("El logaritmo solo está definido para números positivos")
        return math.log(numero, base)