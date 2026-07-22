from colorama import Fore, Style

def calcular_operacion(partes, operacion):
    try:
        if len(partes) < 2:
            print(f"{Fore.RED}Faltan argumentos para operar. Ejemplo: {partes[0]} 5 3{Style.RESET_ALL}\n")
            return
        numeros = [float(x) for x in partes[1:]]
        match operacion:
            case 'sumar':
                res = sum(numeros)
                return res
            case 'restar':
                res = numeros[0] - sum(numeros[1:])
                return res
            case 'multiplicar':
                res = 1
                while numeros and len(numeros) > 0:
                    res *= numeros.pop(0)
                return res
            case 'dividir':
                res = numeros[0]
                for n in numeros[1:]:
                    if n == 0:
                        print(f"{Fore.RED}Error: División por cero{Style.RESET_ALL}\n")
                        return
                    res /= n
                    return res
            case 'promedio':
                res = sum(numeros) / len(numeros)
                return res
    except ValueError:
        print(f"{Fore.RED}Error: Ingresá solo números válidos después del comando {Style.RESET_ALL} \n")

def resolver_expresion_local(expr, signo):
    try:
        while signo in expr:
            i = expr.index(signo)
            if i == 0 or i == len(expr) - 1: break
            izq = float(expr[i - 1])
            der = float(expr[i + 1])
            if signo == '^': res = izq ** der
            elif signo == '/': res = izq / der if der != 0 else 0
            elif signo == '*': res = izq * der
            elif signo == '-': res = izq - der
            elif signo == '+': res = izq + der
            expr[i - 1 : i + 2] = [str(res)]
        print(f"{Fore.GREEN}Resultado = {expr[0]}\n")
    except Exception:
        pass
    except Exception as e:
        print(f"{Fore.RED}Error en el sistema: {e}{Style.RESET_ALL}\n")
