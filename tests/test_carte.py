from collections import Counter


def test_carte_haute():
    ma_main = [
        Carte("As", "Coeur"),
        Carte("Roi", "Trèfle"),
        Carte("dame", "Carreau"),
        Carte("3", "Coeur"),
        Carte("5", "Pique"),
    ]
    assert main_poker(ma_main) == "carte haute"


def test_paire():
    ma_main = [
        Carte("As", "Coeur"),
        Carte("Roi", "Trèfle"),
        Carte("As", "Carreau"),
        Carte("3", "Coeur"),
        Carte("5", "Pique"),
    ]
    assert main_poker(ma_main) == "paire "


def test_carre():
    ma_main = [
        Carte("As", "Coeur"),
        Carte("Roi", "Trèfle"),
        Carte("As", "Carreau"),
        Carte("As", "Coeur"),
        Carte("As", "Pique"),
    ]
    assert main_poker(ma_main) == "carre"


def test_full():
    ma_main = [
        Carte("As", "Coeur"),
        Carte("3", "Trèfle"),
        Carte("As", "Carreau"),
        Carte("As", "Coeur"),
        Carte("3", "Pique"),
    ]
    assert main_poker(ma_main) == "full"


class Carte:
    def __init__(self, valeur: str, couleur: str):
        self.valeur = valeur
        self.couleur = couleur


# def test_counter_carte():
#    print(valeurs)


def main_poker(main: list[Carte]):
    # return ("carte haute")
    valeurs = [Carte.valeur for carte in main]
    compte_valeurs= Counter(valeurs).most_common()
    plus_grande_frequence = Counter(valeurs).most_common()[0][1]
    
    if plus_grande_frequence == 2:
        return "paire"
    if plus_grande_frequence == 3:
        seconde_grande_frequence=compte_valeurs[1][1]
        if seconde_grande_frequence == 2:
             return "full"
        return "brelan"
    if plus_grande_frequence == 4:
        return "carre"
    return ("carte haute")
