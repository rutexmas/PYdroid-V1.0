import random
from colorama import Fore, Style
from blackjack import dinero

def dados (billetera_actual=0, deuda_actual=0):
    caras = [1,2,3,4,5,6]
    if billetera_actual <= 0:
        billetera_actual, deuda_actual = dinero(billetera_actual=billetera_actual, deuda_actual=deuda_actual)

    billetera = billetera_actual
    try:
        while True: 
            print(f'\n{Fore.MAGENTA}{"="*20}\nDADOS v1.0\nTu dinero: ${billetera} | Tu deuda: ${deuda_actual}\n{"="*20}{Style.RESET_ALL}')
            print('> Escribe HELP para conocer los comandos\n> Escribe W (start) para empezar\n> Escribe EXIT para salir')
            user = input('--> ').lower().strip()
            
            match user:
                case 'w':
                    print(f'{Fore.GREEN}{"="*20}\nDADOS v1.0\n{"="*20}{Style.RESET_ALL}')
                case 'help':
                    print(f'{Fore.CYAN}LOS COMANDOS DEL JUEGO SON:\n> Lanzar (l)\n{Style.RESET_ALL}')
                    continue
                case 'exit':
                    print(f'{Fore.MAGENTA}{"="*20}\nJuego terminado\n{"="*20}{Style.RESET_ALL}')
                    break
                case _:
                    print(f'{Fore.RED}Comando inválido. Escribe HELP para conocer los comandos.{Style.RESET_ALL}')
                    continue    

            while True:
                apuesta = input(f"Cuánto deseas apostar? (Máximo ${billetera}): ").strip()
                if apuesta.isdigit():
                    apuesta = int(apuesta)
                    if apuesta < 1 or apuesta > billetera:
                        print(f"Apuesta inválida. Debe ser entre $1 y ${billetera}.")
                    else:
                        break
                else:
                    print("/--Ingresa un número válido--/")

            jugador = random.choice(caras)
            dealer = random.choice(caras)

            print(f"\nTu tirada: {jugador}")
            print(f"Tirada del dealer: {dealer}")

            if jugador > dealer:
                print(f'{Fore.GREEN}--GANASTE--{Style.RESET_ALL}')
                billetera_actual += apuesta
            elif jugador < dealer:
                print(f'{Fore.RED}--PIERDES--{Style.RESET_ALL}')
                billetera_actual -= apuesta
            else:
                print(f'{Fore.YELLOW}--EMPATE--{Style.RESET_ALL}')

            return billetera_actual

    except ValueError:
        print('\n/--ERROR EN EL INPUT--/')