import time



def test_regul2(alimentation, scope, select_mux, enregistrer_mesure):
    alimentation.set_tension(1, 12.0)
    alimentation.set_limite_courant(1, 0.2)
    alimentation.activer_sortie(1)
    time.sleep(1)

    select_mux(8)
    time.sleep(0.5)

    scope.activer_canal(1)
    scope.set_echelle_verticale(1, 1)
    scope.set_offset_verticale(1, 0)
    time.sleep(1.5)
    tension = scope.mesurer('MEAN', 1)

    enregistrer_mesure(mesure=tension, lim_inf=3.00, lim_sup=3.45, unite="V")

    assert 3.00 <= tension <= 3.45, f"Erreur 3.3 V sur TP21, Reçu : {tension} V"
    print(f"\n\033[32mRegulateur 3.3 V OK : {tension} V\033[0m")
