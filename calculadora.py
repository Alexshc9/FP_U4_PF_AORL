# ====================================================
# Nombre del algoritmo: Calculadora basica mejorada
# Autor: Alexis Omar Ramírez López
# Fecha: 28-oct-2025
# Descripción: Emulador de calculadora (mejorada) con operaciones basica
# Versión: 1.0
# Entorno: Python
#====================================================
class Calculadora:
    def __init__(self, numeros=None):
        self._numeros = numeros if numeros is not None else []
        self._historial = []
    
    """---setter and getter---"""
    @property
    def numeros(self):
        return self._numeros
    
    @numeros.setter
    def numeros(self, nuevos_numeros):
        if all(type(num) in (int, float) for num in nuevos_numeros):
            self._numeros = nuevos_numeros
        else:
            raise ValueError("Todos los valores deben ser números")
    
    """---operaciones matemáticas básicas---"""
    def sumar(self):
        if len(self._numeros) < 2:
            raise ValueError("Se necesitan al menos 2 números para sumar")
        resultado = sum(self._numeros)
        self._registrar_operacion('+', resultado)
        return resultado
    
    def restar(self):
        if len(self._numeros) < 2:
            raise ValueError("Se necesitan al menos 2 números para restar")
        resultado = self._numeros[0]
        for num in self._numeros[1:]:
            resultado -= num
        self._registrar_operacion('-', resultado)
        return resultado
    
    def multiplicar(self):
        if len(self._numeros) < 2:
            raise ValueError("Se necesitan al menos 2 números para multiplicar")
        resultado = 1
        for num in self._numeros:
            resultado *= num
        self._registrar_operacion('*', resultado)
        return resultado
    
    def dividir(self):
        if len(self._numeros) < 2:
            raise ValueError("Se necesitan al menos 2 números para dividir")
        if 0 in self._numeros[1:]:
            raise ValueError("No se puede dividir entre cero")
        
        resultado = self._numeros[0]
        for num in self._numeros[1:]:
            resultado /= num
        self._registrar_operacion('/', resultado)
        return resultado
    
    def potencia(self):
        if len(self._numeros) != 2:
            raise ValueError("La potencia requiere exactamente 2 números")
        base, exponente = self._numeros
        resultado = base ** exponente
        self._registrar_operacion('^', resultado)
        return resultado
    
    """---método privado para registro en historial---"""
    def _registrar_operacion(self, operador, resultado):
        if len(self._numeros) == 2 and operador in ['+', '-', '*', '/', '^']:
            operacion_str = f"{self._numeros[0]} {operador} {self._numeros[1]}"
        else:
            operacion_str = f" {operador} ".join(str(num) for num in self._numeros)
        
        self._historial.append({
            'operacion': operacion_str,
            'resultado': resultado
        })
    
    """---visualización del historial---"""
    def ver_historial(self):
        if not self._historial:
            print("No hay operaciones en el historial.")
            return
        
        print("\n" + "="*50)
        print("           HISTORIAL DE OPERACIONES")
        print("="*50)
        contador = 1
        for operacion in self._historial:
            print(f"{contador:2d}. {operacion['operacion']} = {operacion['resultado']}")
            contador += 1
        print("="*50)
    
    """---métodos adicionales para múltiples valores---"""
    def agregar_numero(self, numero):
        if type(numero) in (int, float):
            self._numeros.append(numero)
        else:
            raise ValueError("Debe ser un número")
    
    def limpiar_numeros(self):
        self._numeros = []
    
    def obtener_cantidad_numeros(self):
        return len(self._numeros)