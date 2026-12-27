# Ukážkové dáta pre správcu financií.
#
# Jedna transakcia je slovník, všetky transakcie sú zoznam slovníkov.
# Čiastky sú v celých korunách a vždy sú kladné, podľa kľúča sa určí "typ" - príjem/výdaj. 
# Dátum je text ve tvare RRRR-MM-DD.

transakcie = [
    {'dátum': '2026-10-05', 'typ': 'príjem',  'čiastka': 33000,  'kategória': 'výplata',   'popis': 'výplata'},
    {'dátum': '2026-10-06', 'typ': 'výdaj',   'čiastka': 12000,  'kategória': 'bývanie',   'popis': 'nájom'},
    {'dátum': '2026-10-07', 'typ': 'výdaj',   'čiastka': 1850,   'kategória': 'jedlo',     'popis': 'veľký nákup'},
    {'dátum': '2026-10-12', 'typ': 'výdaj',   'čiastka': 2200,   'kategória': 'doprava',   'popis': 'lítačka'},
    {'dátum': '2026-10-17', 'typ': 'výdaj',   'čiastka': 800,    'kategória': 'zábava',    'popis': 'večera v reštaurácii'},
    {'dátum': '2026-10-24', 'typ': 'výdaj',   'čiastka': 2300,   'kategória': 'jedlo',     'popis': 'veľký nákup'},
    {'dátum': '2026-11-05', 'typ': 'príjem',  'čiastka': 32000,  'kategória': 'výplata',   'popis': 'výplata'},
    {'dátum': '2026-11-02', 'typ': 'výdaj',   'čiastka': 12000,  'kategória': 'bývanie',   'popis': 'nájom'},
    {'dátum': '2026-11-04', 'typ': 'výdaj',   'čiastka': 1630,   'kategória': 'jedlo',     'popis': 'veľký nákup'},
    {'dátum': '2026-11-07', 'typ': 'príjem',  'čiastka': 1500,   'kategória': 'ostatné',   'popis': 'od mamy'},
    {'dátum': '2026-11-10', 'typ': 'výdaj',   'čiastka': 2200,   'kategória': 'doprava',   'popis': 'lítačka'}
]
# Kategórie, ktoré program pozná. Program neakceptuje iné kategórie.
KATEGORIE = ['výplata', 'bývanie', 'jedlo', 'doprava', 'zábava', 'ostatné']

# Mesačné rozpočty: koľko korún ide za mesiac v kategórii nanajvýš utratiť, budú potrebné až v kroku 4.
rozpocty = {'jedlo': 4000, 'doprava': 1000, 'zábava': 1500}