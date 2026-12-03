"""Weerstation: invoer en rapportage voor maximaal zeven dagen."""

def Fahrenheit(temp_celcius):
    return 32 + 1.8 * temp_celcius


def gevoelstemperatuur(temp_celcius, windsnelheid, luchtvochtigheid):
    return temp_celcius - luchtvochtigheid / 100 * windsnelheid


def weerrapport(temp_celcius, windsnelheid, luchtvochtigheid):
    gevoel = gevoelstemperatuur(temp_celcius, windsnelheid, luchtvochtigheid)
    if gevoel < 0:
        return ('Het is heel koud en het stormt! Verwarming helemaal aan!'
                if windsnelheid > 10 else
                'Het is behoorlijk koud! Verwarming aan op de benedenverdieping!')
    if gevoel < 10:
        return ('Het is best koud en het waait; verwarming aan en roosters dicht!'
                if windsnelheid > 12 else
                'Het is een beetje koud, elektrische kachel op de benedenverdieping aan!')
    if gevoel < 22:
        return 'Heerlijk weer, niet te koud of te warm.'
    return 'Warm! Airco aan!'


def vraag_getal(vraag, minimum=None, maximum=None, geheel=False):
    """Geeft None terug bij lege invoer; herhaalt bij ongeldige invoer."""
    while True:
        invoer = input(vraag).strip()
        if not invoer:
            return None
        try:
            waarde = int(invoer) if geheel else float(invoer)
            if not geheel:
                import math
                if not math.isfinite(waarde):
                    raise ValueError
            if (minimum is not None and waarde < minimum) or (maximum is not None and waarde > maximum):
                print(f'Waarde buiten bereik ({minimum} t/m {maximum}). Probeer opnieuw.')
                continue
            return waarde
        except ValueError:
            print('Ongeldige invoer. Vul een geldig getal in of druk Enter om te stoppen.')


def weerstation():
    totaal = 0
    for dag in range(1, 8):
        temp = vraag_getal(f'Wat is op dag {dag} de temperatuur [C]: ')
        if temp is None:
            break
        wind = vraag_getal(f'Wat is op dag {dag} de windsnelheid [m/s]: ', minimum=0)
        if wind is None:
            break
        vocht = vraag_getal(f'Wat is op dag {dag} de vochtigheid [%]: ', 0, 100, geheel=True)
        if vocht is None:
            break
        totaal += temp
        print(f'Het is {temp:.1f}C ({Fahrenheit(temp):.1f}F)')
        print(weerrapport(temp, wind, vocht))
        print(f'Gem. temp tot nu toe is {totaal / dag:.1f}')
        print('=' * 40)
    print('Weerstation afgesloten.\n')
