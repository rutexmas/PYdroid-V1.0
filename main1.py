import random
from colorama import Fore, Style, init
from calculos import calcular_operacion, resolver_expresion_local
from dados import dados

try:
    from blackjack import blackjack, dinero
except ImportError:
    print(f"{Fore.YELLOW}Aviso: No se encontró 'blackjack.py'.{Style.RESET_ALL}")

comandos = {}

deuda_global = 0.0      
billetera_global = 100.0   

print(f'{Fore.RED}{"="*25}\n   PYdroid.OS v1.0\n{"="*25}{Style.RESET_ALL}')

def comando(nombre):
    def decorator(funcion):
        comandos[nombre.lower()] = funcion
        return funcion
    return decorator

@comando('sumar')
def cmd_sumar(partes): 
    print(f'{Fore.GREEN}Resultado = {calcular_operacion(partes, "sumar")}{Style.RESET_ALL}\n')

@comando('restar')
def cmd_restar(partes): 
    print(f'{Fore.GREEN}Resultado = {calcular_operacion(partes, "restar")}{Style.RESET_ALL}\n')

@comando('multiplicar')
def cmd_multiplicar(partes): 
    print(f'{Fore.GREEN}Resultado = {calcular_operacion(partes, "multiplicar")}{Style.RESET_ALL}\n')

@comando('dividir')
def cmd_dividir(partes): 
    print(f'{Fore.GREEN}Resultado = {calcular_operacion(partes, "dividir")}{Style.RESET_ALL}\n')

@comando('promedio')
def cmd_promedio(partes): 
    print(f'{Fore.GREEN}Resultado = {calcular_operacion(partes, "promedio")}{Style.RESET_ALL}\n')

@comando('resolver')
def cmd_resolver(partes):
    if len(partes) < 2:
        print(f'{Fore.RED}/--Faltan argumentos--/{Style.RESET_ALL}\n')
        return
    expr = partes[1:].copy()
    for signo in ['^', '/', '*', '-', '+']:
        resolver_expresion_local(expr, signo)
    if expr and len(expr) > 0:
        print(f'{Fore.GREEN}Resultado = {expr[0]}{Style.RESET_ALL}\n')
    else:
        print(f'{Fore.RED}No se puede calcular{Style.RESET_ALL}.\n')

@comando('black')
def cmd_black(partes):
    global billetera_global, deuda_global
    billetera_global, deuda_global = blackjack(billetera_actual=billetera_global, deuda_actual=deuda_global)

@comando('blackjack')
def cmd_blackjack(partes):
    cmd_black(partes)

@comando('deuda')
def cmd_deuda(partes):
    global billetera_global, deuda_global
    billetera_global, deuda_global = dinero(billetera_actual=billetera_global, deuda_actual=deuda_global)

@comando('dados')
def cmd_dados(partes):
    global billetera_global, deuda_global
    billetera_global = dados(billetera_actual=billetera_global, deuda_actual=deuda_global)

@comando('billetera')
def cmd_billetera(partes):
    global billetera_global, deuda_global
    print(f'\nTienes {Fore.GREEN}${billetera_global}{Style.RESET_ALL} en tu billetera y una deuda de {Fore.RED}${deuda_global}{Style.RESET_ALL}.')
    print('¿Querés usar el banco para depositar, pagar o pedir prestado? (si/no)')
    user = input('>>> ').lower().strip()
    if user == 'si':
        billetera_global, deuda_global = dinero(billetera_actual=billetera_global, deuda_actual=deuda_global)
    else:
        print("No se hizo nada.\n")

@comando('ayuda')
def cmd_ayuda(*args):
    print(f"\n{Fore.CYAN}Comandos disponibles en PYdroid.OS:{Style.RESET_ALL}")
    lista_comandos = ", ".join(sorted(list(set(comandos.keys()))))
    print(f"> {lista_comandos}\n")

@comando('salir')
def cmd_salir(*args):
    print('Saliendo de PYdroid.OS...')
    exit()

while True:
    try:
        print('Escribe AYUDA para conocer los comandos')
        user_input = input('>>> ').strip()
        
        if not user_input:
            continue
            
        partes = user_input.split()
        cmd_principal = partes[0].lower()
        
        if cmd_principal in comandos:
            comandos[cmd_principal](partes)
        else:
            print(f'{Fore.RED}Comando inválido. Escribe AYUDA para conocer los comandos.{Style.RESET_ALL}\n')
            
    except KeyboardInterrupt:
        print('\nSaliendo...')
        break
    except Exception as e:
        print(f'{Fore.RED}/--ERROR EN EL INPUT--/: {e}\n')
