import time
#python -m pytest -s tests/testPyTest/test_12_regulateur_TP21.py  

def test_regul2_0HZ(alimentation, scope, select_mux, port_serie, enregistrer_mesure):
    alimentation.set_tension(1, 12.0)
    alimentation.set_limite_courant(1, 0.2)
    alimentation.activer_sortie(1)
    time.sleep(1)

    select_mux(7)
    time.sleep(0.5)

    scope.activer_canal(1)
    scope.set_echelle_verticale(1, 0.5)
    scope.set_echelle_horizontale(50e-3)
    scope.set_offset_verticale(1, 0)
    time.sleep(1)

    port_serie.reset_input_buffer()
    port_serie.write(b"a")
    time.sleep(2)

    tension_a = scope.mesurer('MEAN', 1)*3
    
    enregistrer_mesure(mesure=tension_a, lim_inf=2.00, lim_sup=2.40, unite="V")
#Mesuré avec getvoltage
    assert 2.00 <= tension_a <= 2.4, f"Erreur 3.3 V sur TP18, Reçu : {tension_a} V"

    print(f"\n\033[32m10000Hz = {tension_a} V\033[0m")
    
def test_regul2_10KHZ(alimentation, scope, port_serie, enregistrer_mesure):
    alimentation.set_tension(1, 12.0)
    alimentation.set_limite_courant(1, 0.2)
    alimentation.activer_sortie(1)
    time.sleep(1)

    #select_mux(7)
    scope.activer_canal(1)
    scope.set_echelle_verticale(1, 0.5)
    scope.set_echelle_horizontale(50e-3)
    scope.set_offset_verticale(1, 0)
    time.sleep(1.5)
        
        
    port_serie.write(b"b")
    time.sleep(1.5)
    tension_b = scope.mesurer('MEAN', 1)*3
        

    enregistrer_mesure(mesure=tension_b, lim_inf=3.7, lim_sup=4.17, unite="V")
#Mesuré avec getvoltage
    assert 3.7 <= tension_b <= 4.17, f"Erreur 3.3 V sur TP18, Reçu : {tension_b} V"
        
    print(f"\n\033[32m10000Hz = {tension_b} V\033[0m")

