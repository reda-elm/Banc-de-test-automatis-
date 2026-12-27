import time

def test_courant_TP10(scope, alimentation, select_mux, port_serie, enregistrer_mesure):
    alimentation.set_tension(1, 12.0)
    alimentation.set_limite_courant(1, 0.2)
    alimentation.activer_sortie(1)
    time.sleep(1)

    port_serie.reset_input_buffer()
   
    port_serie.write(b"b")                   # sortie environ 3,97 V = 120 mA dans 33 ohm
    time.sleep(2)

    select_mux(4)                            # C5 = TP10
    time.sleep(0.5)

    scope.activer_canal(1)
    scope.set_echelle_verticale(1, 0.05)
    scope.set_echelle_horizontale(50e-3)
    time.sleep(1.5)

    tension = scope.mesurer('MEAN', 1)       # 1 V = 1 A
    courant_mA = tension * 1000
    
    enregistrer_mesure(mesure=tension, lim_inf=0.10, lim_sup=0.25, unite="V")
    
    assert 0.10 <= tension <= 0.25, f"Erreur courant TP10, Reçu : {tension:.3f} V ({courant_mA:.0f} mA)"
    print(f"\n\033[32mTP10 Courant OK : {tension:.3f} V ({courant_mA:.0f} mA)\033[0m")