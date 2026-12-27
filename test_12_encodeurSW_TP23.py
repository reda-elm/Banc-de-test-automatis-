import time

def test_bouton_SW_TP23(alimentation, scope, select_mux, enregistrer_mesure):
    alimentation.set_tension(1, 12.0)
    alimentation.set_limite_courant(1, 0.2)
    alimentation.activer_sortie(1)
    time.sleep(1.5)

    select_mux(11)                              # C11 = TP23 (bouton SW)
    time.sleep(0.5)
    scope.activer_canal(1)
    scope.set_echelle_verticale(1, 1)
    scope.set_echelle_horizontale(50e-3)
    scope.set_offset_verticale(1, 0)
    time.sleep(1.5)

    # Bouton relache -> etat haut
    haut = scope.mesurer('MEAN', 1)

    # Bouton appuye -> etat bas
    input("\n>>> Maintenez le bouton enfonce, puis appuyez sur ENTREE...")
    time.sleep(1.5)                             # garder le bouton enfonce
    bas = scope.mesurer('MEAN', 1)
    print(">>> Vous pouvez relacher le bouton.")

    enregistrer_mesure(mesure=bas, lim_inf=0, lim_sup=0.3, unite="V")
    assert 3.0 <= haut <= 3.5, f"Etat haut TP23 (relache) : {haut:.2f} V"
    assert bas <= 0.3, f"Etat bas TP23 (appuye) : {bas:.2f} V"
    print(f"\033[32mBouton OK : relache = {haut:.2f} V, appuye = {bas:.2f} V\033[0m")