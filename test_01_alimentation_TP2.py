import time


def test_alimentation_tp2(alimentation, scope, select_mux, enregistrer_mesure):
    alimentation.set_limite_courant(1, 0.2)
    alimentation.set_tension(1, 12.0)
    alimentation.activer_sortie(1)
    time.sleep(1)

    select_mux(0)
    scope.activer_canal(1)
    scope.set_echelle_verticale(1, 2)  
    scope.set_offset_verticale(1, 0)
    time.sleep(1.5)
    mesure = scope.mesurer('MEAN', 1)
    assert mesure is not None, "Lecture oscilloscope invalide (signal hors ecran ?)"
    tension = mesure * 3 #Diviseur 10k/(20k+10k) = 1/3

    
    print(f"Alim CH1 : {alimentation.mesurer_tension(1)} V / {alimentation.mesurer_courant(1)} A")
   
    print(f"Scope C1 sonde : {scope.query('CHAN1:PROB?').strip()} / impedance : {scope.query('CHAN1:IMP?').strip()}")

    enregistrer_mesure(mesure=tension, lim_inf=11.4, lim_sup=12.7, unite="V") #enregistre CSV

    assert 11.4 <= tension <= 12.7, f"Tension alimentation hors plage attendue : {tension} V"
    print(f"\n\033[32mAlimentation 12 V OK : {tension} V\033[0m")
    
    
    
