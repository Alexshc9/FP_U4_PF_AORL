# ====================================================
# Nombre del algoritmo: interpretador de la calculadora
# Autor: Alexis Omar Ramírez López
# Fecha: 28-oct-2025
# Descripción: interpreta el codigo de la calculadora basica
# Versión: 1.0
# Entorno: Python
#====================================================
def interpretar_expresion(expresion):
    """
    Interpreta expresiones matemáticas con múltiples números y operadores
    Soporta: +, -, *, /, ^
    Formatos aceptados: 
    - 5 + 3 + 2
    - 10-5-2
    - 2^3
    - 2 * 3 * 4
    """
    # Limpiar y preparar la expresión
    expresion = expresion.strip()
    
    # Buscar operadores de potencia primero (tienen mayor precedencia)
    if '^' in expresion:
        partes = expresion.split('^', 1)
        if len(partes) == 2:
            try:
                num1 = float(partes[0].strip())
                num2 = float(partes[1].strip())
                return [num1, num2], '^'
            except ValueError:
                return None, None
    
    # Buscar otros operadores
    operadores = ['+', '-', '*', '/']
    
    for operador in operadores:
        if operador in expresion:
            partes = expresion.split(operador)
            if len(partes) >= 2:
                try:
                    numeros = [float(parte.strip()) for parte in partes]
                    return numeros, operador
                except ValueError:
                    return None, None
    
    return None, None

def interpretar_expresion_avanzada(expresion):
    """
    Versión más avanzada que permite expresiones como "2+3+4" o "5*6*2"
    """
    # Encontrar todos los operadores en la expresión
    operadores_encontrados = []
    for char in expresion:
        if char in ['+', '-', '*', '/', '^']:
            operadores_encontrados.append(char)
    
    if not operadores_encontrados:
        return None, None
    
    # Usar el primer operador encontrado para dividir (simplificado)
    operador = operadores_encontrados[0]
    partes = expresion.split(operador)
    
    try:
        numeros = [float(parte.strip()) for parte in partes]
        return numeros, operador
    except ValueError:
        return None, None