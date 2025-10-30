# ====================================================
# Nombre del algoritmo: Calculadora basica mejorada proyecto final
# Autor: Alexis Omar Ramírez López
# Fecha: 28-oct-2025
# Descripción: Emulador de calculadora (mejorada) con operaciones basica
# Versión: 1.0
# Entorno: Python
#====================================================
from calculadora import Calculadora
from interpretador import interpretar_expresion, interpretar_expresion_avanzada

def mostrar_ayuda():
    print("\n" + "="*60)
    print("                  CALCULADORA AVANZADA - AYUDA")
    print("="*60)
    print("FORMATOS ACEPTADOS:")
    print("  • 5 + 3 + 2           → Suma múltiple")
    print("  • 10 - 5 - 2          → Resta múltiple") 
    print("  • 2 * 3 * 4           → Multiplicación múltiple")
    print("  • 20 / 2 / 2          → División múltiple")
    print("  • 2 ^ 3               → Potencia (2 elevado a 3)")
    print("  • 5+3+2               → Sin espacios también funciona")
    print("\nCOMANDOS ESPECIALES:")
    print("  • historial           → Ver todas las operaciones")
    print("  • ayuda               → Mostrar esta ayuda")
    print("  • salir               → Terminar el programa")
    print("  • limpiar             → Limpiar números actuales")
    print("="*60)

def main():
    calc = Calculadora()
    
    print("="*50)
    print("       CALCULADORA AVANZADA CON POO")
    print("="*50)
    print("Escribe 'ayuda' para ver formatos aceptados y comandos")
    print("="*50)
    
    while True:
        try:
            entrada = input("\nIngresa la operación: ")
            
            # Comandos especiales
            if entrada.strip().lower() == "salir":
                print("¡Hasta pronto!")
                break
            
            elif entrada.strip().lower() == "historial":
                calc.ver_historial()
                continue
            
            elif entrada.strip().lower() == "ayuda":
                mostrar_ayuda()
                continue
            
            elif entrada.strip().lower() == "limpiar":
                calc.limpiar_numeros()
                print("Números limpiados. Listo para nueva operación.")
                continue
            
            # Interpretar expresión matemática
            numeros, operador = interpretar_expresion_avanzada(entrada)
            
            if not numeros or not operador:
                print("❌ Expresión no válida. Escribe 'ayuda' para ver formatos aceptados.")
                continue
            
            # Configurar la calculadora con los números
            calc.numeros = numeros
            
            # Ejecutar la operación correspondiente
            try:
                if operador == '+':
                    resultado = calc.sumar()
                    print(f"✅ Resultado: {resultado}")
                
                elif operador == '-':
                    resultado = calc.restar()
                    print(f"✅ Resultado: {resultado}")
                
                elif operador == '*':
                    resultado = calc.multiplicar()
                    print(f"✅ Resultado: {resultado}")
                
                elif operador == '/':
                    resultado = calc.dividir()
                    print(f"✅ Resultado: {resultado}")
                
                elif operador == '^':
                    resultado = calc.potencia()
                    print(f"✅ Resultado: {resultado}")
                
                # Limpiar para la siguiente operación
                calc.limpiar_numeros()
                
            except ValueError as e:
                print(f"❌ Error: {e}")
            except ZeroDivisionError:
                print("❌ Error: No se puede dividir entre cero")
            except Exception as e:
                print(f"❌ Error inesperado: {e}")
                
        except KeyboardInterrupt:
            print("\n\n¡Programa interrumpido! Hasta pronto.")
            break
        except Exception as e:
            print(f"❌ Error general: {e}")

if __name__ == "__main__":
    main()