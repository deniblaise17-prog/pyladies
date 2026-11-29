# Modul ke cvičení 2 – Vlastní modul od nuly.

def ramcek(text):
    okraj = "*" * (len(text) + 4)
    return okraj + "\n* " + text + " *\n" + okraj


def kricat(text):
    return text.upper() + "!"