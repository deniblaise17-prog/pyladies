def za_rok(vstup):
    if vstup.isdigit():
        print(f'Za rok budeš mať bude {int(vstup) + 1}')
    else:
        print(f'To nie je číslo.')

za_rok('30')        # Za rok budeš mať 31
za_rok('tridsať')    # To nie je číslo.
za_rok('')          # To nie je číslo.