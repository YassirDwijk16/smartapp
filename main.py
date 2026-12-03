"""Startpunt van SmartApp."""
from weerstation import weerstation
from controller import smart_app_controller
from live_weer import live_weer


def main():
    while True:
        print('\n=== SMARTAPP ===')
        print('1. Weerstation\n2. Smart App Controller\n3. Live weer Utrecht\n4. Stoppen')
        keuze = input('Maak je keuze: ').strip()
        if keuze == '1':
            weerstation()
        elif keuze == '2':
            smart_app_controller()
        elif keuze == '3':
            live_weer()
        elif keuze == '4':
            print('Tot ziens!')
            break
        else:
            print('Ongeldige keuze. Kies 1, 2, 3 of 4.')


if __name__ == '__main__':
    main()
