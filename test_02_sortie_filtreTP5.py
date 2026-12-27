import time

def test_filtre_TP5(scope, alimentation, select_mux, port_serie, enregistrer_mesure):
    alimentation.set_tension(1, 12.0)
    alimentation.set_limite_courant(1, 0.2)
    alimentation.activer_sortie(1)
    time.sleep(1)

    select_mux(1)                           
    scope.activer_canal(1)
    scope.set_echelle_verticale(1, 0.2)
    scope.set_echelle_horizontale(50e-3)
    scope.set_offset_verticale(1, 0)
    time.sleep(0.5)

    # PWM 0 = TP5 ≈ 0 V
    port_serie.reset_input_buffer()
    port_serie.write(b"a")
    time.sleep(1.5)
    moy_a = scope.mesurer('MEAN', 1)
    enregistrer_mesure(mesure=moy_a, lim_inf=-0.05, lim_sup=0.05, unite="V")
    assert -0.05 <= moy_a <= 0.05, f"TP5 avec PWM 0 %, Reçu : {moy_a:.3f} V"

 # PWM 15,26 % x 3v3 = TP5 ≈ 0,504 V
    port_serie.reset_input_buffer()
    port_serie.write(b"b")
    time.sleep(1.5)
    moy_b = scope.mesurer('MEAN', 1)
    enregistrer_mesure(mesure=moy_b, lim_inf=0.478, lim_sup=0.529, unite="V")
    
    assert 0.478 <= moy_b <= 0.529, f"TP5 moyenne avec PWM 15 %, Reçu : {moy_b:.3f} V"
   
    print(f"\n\033[32mTP5 Filtre OK : a = {moy_a:.3f} V, b = {moy_b:.3f} V\033[0m")
