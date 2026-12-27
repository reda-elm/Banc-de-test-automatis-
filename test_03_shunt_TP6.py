import time


def test_shunt(scope, alimentation, select_mux, enregistrer_mesure):
    alimentation.set_tension(1, 12.0)
    alimentation.set_limite_courant(1, 0.2)
    alimentation.activer_sortie(1)
    time.sleep(1)

    select_mux(2)
    scope.set_echelle_verticale(1, 1)
    time.sleep(0.5)
    tension = scope.mesurer('MEAN', 1) * 3 # Diviseur

    enregistrer_mesure(mesure=tension, lim_inf=11.4, lim_sup=12.7, unite="V")

    assert 11.4 <= tension <= 12.7, f"Erreur TP6, Reçu : {tension} V"
    print(f"\n\033[32mTP6 (apres R4) OK : {tension} V\033[0m")
