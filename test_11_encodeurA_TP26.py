import time

def test_encodeur_A_TP26(alimentation, scope, select_mux, enregistrer_mesure):
    alimentation.set_tension(1, 12.0)
    alimentation.set_limite_courant(1, 0.2)
    alimentation.activer_sortie(1)
    time.sleep(1.5)

    select_mux(10)                               # C10 = TP26 (signal A)
    time.sleep(0.5)
    scope.activer_canal(1)
    scope.set_echelle_verticale(1, 1)
    scope.set_echelle_horizontale(50e-3)
    scope.set_offset_verticale(1, 0)

    arduino = select_mux.port
    arduino.reset_input_buffer()
    arduino.write(b"G50\n")                     # quadrature pendant ~4 s
    time.sleep(1.5)                             # mesurer pendant la rotation

    haut = scope.mesurer('TOP', 1)
    bas = scope.mesurer('BASE', 1)

    arduino.timeout = 5                         # attendre la fin de la rotation
    arduino.readline()
    arduino.timeout = 1

    enregistrer_mesure(mesure=haut, lim_inf=3.0, lim_sup=3.5, unite="V")
    assert haut is not None and bas is not None, "Aucun signal sur TP26"
    assert 3.0 <= haut <= 3.5, f"Etat haut TP26 : {haut:.2f} V"
    assert bas <= 0.3, f"Etat bas TP26 : {bas:.2f} V"
    print(f"\n\033[32mEncodeur A (TP26) OK : haut = {haut:.2f} V, bas = {bas:.2f} V\033[0m")