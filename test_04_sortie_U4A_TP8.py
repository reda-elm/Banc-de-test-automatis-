import time


def test_sortie_U4A(scope, alimentation, select_mux, port_serie, enregistrer_mesure):
    alimentation.set_tension(1, 12.0)
    alimentation.set_limite_courant(1, 0.5)
    alimentation.activer_sortie(1)
    time.sleep(1)
    
    
    
    
    port_serie.reset_input_buffer()
    port_serie.write(b"b") # 10 000 (15.26%)
    time.sleep(2)

    select_mux(3)
    time.sleep(0.5)
    
    scope.activer_canal(1)
    scope.set_echelle_verticale(1, 1)
    scope.set_echelle_horizontale(50e-3)  
    scope.set_offset_verticale(1, 0)
    time.sleep(1.5)
    tension = scope.mesurer('MEAN', 1)*3

    enregistrer_mesure(mesure=tension, lim_inf=2.58, lim_sup=2.86, unite="V")
# Gain = 5.4 donc 0.504(b) x 5,4 = 2,72v
    assert 2.58 <= tension <= 2.86, f"Erreur sortie de U4A sur TP8, Reçu : {tension} V"
    print(f"\n\033[32mTP8 Ampli U4A OK : {tension} V\033[0m")
