import time


def test_pwm_tp15(alimentation, scope, select_mux, port_serie, enregistrer_mesure):
    alimentation.set_tension(1, 12.0)
    alimentation.set_limite_courant(1, 0.2)
    alimentation.activer_sortie(1)
    time.sleep(1)

    # 1. Activer le PWM(10 000)
    port_serie.reset_input_buffer()
    port_serie.write(b"b")
    time.sleep(2)

    select_mux(6)
    time.sleep(0.5)
    scope.activer_canal(1)
    scope.set_echelle_verticale(1, 1)
    scope.set_echelle_horizontale(50e-3) 
    time.sleep(1.5)

    # Mesurer le niveau haut, le niveau bas et la valeur moyenne
    haut = scope.mesurer("TOP", 1)   
    bas = scope.mesurer("BASE", 1)  
    freq = scope.mesurer("FREQ", 1)
    time.sleep(1.5)

    enregistrer_mesure(mesure=haut, lim_inf=3.1, lim_sup=3.5, unite="V")
    assert 3.1 <= haut <= 3.5, f"Niveau haut PWM invalide sur TP15 : {haut:.2f} V"
    
    enregistrer_mesure(mesure=bas, lim_inf=-0.1, lim_sup=0.2, unite="V")
    assert -0.1 <= bas <= 0.2, f"Niveau bas PWM invalide sur TP15 : {bas:.2f} V"
    
    enregistrer_mesure(mesure=freq, lim_inf=9.500, lim_sup=10.500, unite="Hz")
    assert 9.500 <= freq <= 10.500, f"Fréquence PWM invalide sur TP15 : {freq:.2f} Hz"

    print(
        f"\n\033[32mTP15 PWM OK -> Haut: {haut:.2f} V | Bas: {bas:.2f} V | Freq: {freq:.2f} Hz\033[0m"
    )
