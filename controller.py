"""Smart App Controller: bestand lezen, actuatoren berekenen en overschrijven."""
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent / 'data'
INPUT_FILE = DATA_DIR / 'invoer.txt'
OUTPUT_FILE = DATA_DIR / 'uitvoer.txt'


def lees_dagen(inputFile):
    with open(inputFile, encoding='utf-8') as bestand:
        regels = bestand.readlines()
    dagen = []
    for regelnummer, regel in enumerate(regels[1:], start=2):
        if not regel.strip():
            continue
        velden = regel.split()
        if len(velden) != 5:
            raise ValueError(f'Regel {regelnummer}: verwacht 5 velden.')
        datum, personen, setpoint, buiten, neerslag = velden
        personen = int(personen)
        setpoint, buiten, neerslag = map(float, (setpoint, buiten, neerslag))
        if personen < 0 or neerslag < 0:
            raise ValueError(f'Regel {regelnummer}: personen en neerslag mogen niet negatief zijn.')
        dagen.append((datum, personen, setpoint, buiten, neerslag))
    return dagen


def aantal_dagen(inputFile):
    return len(lees_dagen(inputFile))


def auto_bereken(inputFile, outputFile):
    dagen = lees_dagen(inputFile)
    regels = []
    for datum, personen, setpoint, buiten, neerslag in dagen:
        verschil = setpoint - buiten
        cv = 100 if verschil >= 20 else 50 if verschil >= 10 else 0
        ventilatie = min(personen + 1, 4)
        bewatering = neerslag < 3
        regels.append(f'{datum};{cv};{ventilatie};{bewatering}\n')
    with open(outputFile, 'w', encoding='utf-8') as bestand:
        bestand.writelines(regels)


def overwrite_settings(outputFile):
    """Retourneert 0 bij succes, -1 bij onbekende datum, -3 bij ongeldige keuze."""
    with open(outputFile, encoding='utf-8') as bestand:
        regels = [regel.strip().split(';') for regel in bestand if regel.strip()]
    datum = input('Welke datum (dd-mm-jjjj)? ').strip()
    index = next((i for i, regel in enumerate(regels) if regel[0] == datum), None)
    if index is None:
        return -1
    keuze = input('Systeem (1=CV, 2=ventilatie, 3=bewatering): ').strip()
    if keuze not in ('1', '2', '3'):
        return -3
    waarde = input('Nieuwe gehele waarde: ').strip()
    try:
        nummer = int(waarde)
    except ValueError:
        return -3
    grenzen = {'1': 100, '2': 4, '3': 1}
    if not 0 <= nummer <= grenzen[keuze]:
        return -3
    regels[index][int(keuze)] = str(bool(nummer)) if keuze == '3' else str(nummer)
    with open(outputFile, 'w', encoding='utf-8') as bestand:
        for regel in regels:
            bestand.write(';'.join(regel) + '\n')
    return 0


def smart_app_controller():
    while True:
        print('\n--- SMART APP CONTROLLER ---')
        print('1. Aantal dagen\n2. Actuatoren automatisch berekenen\n3. Waarde overschrijven\n4. Terug')
        keuze = input('Keuze: ').strip()
        try:
            if keuze == '1':
                print(f'Aantal dagen: {aantal_dagen(INPUT_FILE)}')
            elif keuze == '2':
                auto_bereken(INPUT_FILE, OUTPUT_FILE)
                print(f'Berekening opgeslagen in {OUTPUT_FILE.name}.')
            elif keuze == '3':
                resultaat = overwrite_settings(OUTPUT_FILE)
                meldingen = {0: 'Waarde succesvol aangepast.', -1: 'Datum niet gevonden.', -3: 'Ongeldig systeem of ongeldige waarde.'}
                print(meldingen[resultaat])
            elif keuze == '4':
                return
            else:
                print('Kies een optie van 1 t/m 4.')
        except (FileNotFoundError, PermissionError, ValueError, OSError) as fout:
            print(f'Kan bestand niet verwerken: {fout}')
            if isinstance(fout, FileNotFoundError):
                print('Bereken eerst de actuatoren als het uitvoerbestand ontbreekt.')
