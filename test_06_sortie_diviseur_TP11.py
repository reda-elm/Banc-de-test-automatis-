import time


def test_sortie_diviseur(scope, alimentation, select_mux, port_serie, enregistrer_mesure):
    alimentation.set_tension(1, 12.0)
    alimentation.set_limite_courant(1, 0.2)
    alimentation.activer_sortie(1)
    time.sleep(1)

    port_serie.reset_input_buffer()
    
    port_serie.write(b"b")
    time.sleep(2)

    select_mux(5)
    time.sleep(0.5)
    scope.activer_canal(1)
    scope.set_echelle_verticale(1, 1)
    scope.set_echelle_horizontale(50e-3)  
    scope.set_offset_verticale(1, 0)
    time.sleep(1.5)
    tension = scope.mesurer('MEAN', 1)

    enregistrer_mesure(mesure=tension, lim_inf=0.33, lim_sup=0.64, unite="V")
#3,97(sortie) × 0,1435(R10/R18) = 0,57 V
    assert 0.33 <= tension <= 0.64, f"Erreur 0.5 V sur TP11, Reçu : {tension} V"
    print(f"\n\033[32mDiviseur 0.5 V OK : {tension} V\033[0m")
