import random
from colorama import Fore, Style

def valor_cartas(mano):
    """Calcula el puntaje total manejando los ases al final de forma dinámica"""
    total = 0
    ases = 0
    for carta in mano:
        if carta in ['J', 'Q', 'K']:
            total += 10
        elif carta == 'A':
            ases += 1
            total += 11
        else:
            total += int(carta)       
            
    while total > 21 and ases > 0:
        total -= 10
        ases -= 1
    return total

def dinero(billetera_actual, deuda_actual):
    print(f'\n{Fore.RED}{"="*20}\nDINERO v1.0\n{"="*20}{Style.RESET_ALL}')

    if deuda_actual > 0:
        print(f'\n{Fore.RED}{"="*20}\n¡TIENES UNA DEUDA! ¡PÁGALA!\nTu deuda es de ${deuda_actual}\n{"="*20}{Style.RESET_ALL}')
        user = input('Ingresa cuánto quieres pagar:\n--> ').strip()
        pago = int(user) if user.isdigit() else 0
        
        if pago > 0:
            if pago > billetera_actual:
                print(f'{Fore.RED}No tienes suficiente dinero en tu billetera.{Style.RESET_ALL}')
            elif pago <= deuda_actual:
                deuda_actual -= pago
                billetera_actual -= pago
                print(f'{Fore.GREEN}Has pagado ${pago}. Tu deuda actual es de ${deuda_actual}. Billetera: ${billetera_actual}{Style.RESET_ALL}')
            else:
                pago_maximo = deuda_actual
                billetera_actual -= pago_maximo
                deuda_actual = 0
                print(f'{Fore.GREEN}Has liquidado toda tu deuda. Billetera: ${billetera_actual}{Style.RESET_ALL}')

        return billetera_actual, deuda_actual

    if deuda_actual == 0:
        while True:
            try:
                print("¿Quieres pedir un préstamo? (Ingresa monto entre 1 y 100 dólares):")
                user = input('--> ').strip()
                if user.isdigit():
                    cantidad = int(user)
                    if cantidad > 100:
                        print('No puedes pedir más de 100 dólares.')
                    elif cantidad < 1:
                        print('No puedes pedir menos de 1 dólar.')
                    else:
                        print(f'{Fore.GREEN}Has recibido {cantidad} dólares. (Se genera una deuda con 20% de interés){Style.RESET_ALL}')
                        billetera_actual += cantidad
                        deuda_actual = cantidad * 1.2  
                        return billetera_actual, deuda_actual
                else:
                    print('Ingresa un número entero válido.')
            except Exception:
                print('Error en la transacción.')

def cartas_dealer(dealer, total, cartas, billetera, apuesta):
    while valor_cartas(dealer) < 17:
        dealer.append(cartas.pop())
                            
    tot_dealer = valor_cartas(dealer)
    print(f'Dealer final: {dealer} - Total: {tot_dealer}')
                        
    if tot_dealer > 21 or total > tot_dealer:
        print(f'{Fore.GREEN}--GANASTE--{Style.RESET_ALL}')
        return billetera + apuesta
    elif total < tot_dealer:
        print(f'{Fore.RED}--PIERDES--{Style.RESET_ALL}')
        return billetera - apuesta
    else:
        print(f'{Fore.YELLOW}--EMPATE--{Style.RESET_ALL}')
        return billetera

def blackjack(billetera_actual=0, deuda_actual=0):
    if billetera_actual <= 0:
        billetera_actual, deuda_actual = dinero(billetera_actual=billetera_actual, deuda_actual=deuda_actual)
    
    billetera = billetera_actual

    mazo = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K'] * 4
    
    while True:
        if billetera <= 0:
            print(f'\n{Fore.RED}{"="*20}\nNO TIENES DINERO, VETE POBRE\n{"="*20}{Style.RESET_ALL}')
            break

        print(f'\n{Fore.BLUE}{"="*20}\nBLACKJACK v1.0\nTu dinero: ${billetera} | Tu deuda: ${deuda_actual}\n{"="*20}{Style.RESET_ALL}')
        print('> Escribe HELP para conocer los comandos\n> Escribe W (start) para empezar\n> Escribe EXIT para salir')
        
        user = input('--> ').lower().strip()
        
        match user:
            case 'w':
                print(f'{Fore.GREEN}{"="*20}\nBLACKJACK v1.0\n{"="*20}{Style.RESET_ALL}')
            case 'help':
                print(f'{Fore.CYAN}LOS COMANDOS DEL JUEGO SON:\n> Hit (a)\n> Stand (s)\n> Double Down (d)\n{Style.RESET_ALL}')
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
                print("Ingresa un número válido.")

        cartas = mazo.copy()
        random.shuffle(cartas)
        jugador = [cartas.pop(), cartas.pop()]
        dealer = [cartas.pop()]
        
        while True:
            total = valor_cartas(jugador)   
            print(f'\nJugador: {jugador} - Total: {total}')
            print(f'Dealer:  {dealer}  - Total: {valor_cartas(dealer)}')
            
            if total == 21:
                print(f"{Fore.GREEN}¡Blackjack!{Style.RESET_ALL}")
                billetera += int(apuesta * 1.5)
                break
            elif total > 21:
                print(f"{Fore.RED}Te pasaste de 21\n /--PIERDES--/{Style.RESET_ALL}")
                billetera -= apuesta
                break
            
            user1 = input('Qué deseas hacer? (Hit (a) / Stand (s) / Double Down (d)): ').lower().strip()

            match user1:
                case 'a':
                    jugador.append(cartas.pop())
                case 's':
                    billetera = cartas_dealer(dealer, total, cartas, billetera, apuesta)
                    break
                case 'd':
                    if billetera < (apuesta * 2):
                        print("No tienes suficiente dinero para duplicar la apuesta.")
                        continue
                    
                    apuesta *= 2
                    jugador.append(cartas.pop())
                    total = valor_cartas(jugador)
                    print(f'\nJugador (Mano final): {jugador} - Total: {total}')
                    
                    if total > 21:
                        print(f'{Fore.RED}--PIERDES--{Style.RESET_ALL}')
                        billetera -= apuesta
                        break
                    
                    billetera = cartas_dealer(dealer, total, cartas, billetera, apuesta)
                    break
                case _:
                    print(f'{Fore.RED}Comando inválido, elige \'Hit\', \'Stand\' o \'Double Down\'{Style.RESET_ALL}')

    return billetera, deuda_actual
