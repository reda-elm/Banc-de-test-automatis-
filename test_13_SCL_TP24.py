import time


def test_SCL(scope, select_mux,alimentation, enregistrer_mesure, port_serie):
   

    alimentation.set_tension(1, 12.0)
    alimentation.set_limite_courant(1, 0.2)
    alimentation.activer_sortie(1)
    time.sleep(1.5)
    
    
    select_mux(12)
    time.sleep(0.5)
    scope.activer_canal(1)
    scope.set_echelle_verticale(1, 1)
    scope.set_echelle_horizontale(10e-6)
    scope.set_offset_verticale(1, 0)

    port_serie.reset_input_buffer()
    port_serie.write(b"i")                  # 2 s de trafic I2C
    time.sleep(0.3)

    freq = None
    debut = time.time()
    while time.time() - debut < 1.5:        # on essaie pendant 1,5 s
        freq = scope.mesurer('FREQ', 1)
        if freq is not None:
            break
        time.sleep(0.1)

    port_serie.timeout = 3                  # attendre la fin du test EEPROM
    port_serie.readline()
    port_serie.timeout = 1

    enregistrer_mesure(mesure=freq, lim_inf=80000, lim_sup=105000, unite="Hz")
    assert freq is not None, "Aucune fréquence détectée sur SCL"
    assert 80000 <= freq <= 105000 , f"SCL invalide : {freq:.0f} Hz"