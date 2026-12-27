import time

def test_eeprom(alimentation, port_serie, enregistrer_mesure):
    alimentation.set_tension(1, 12.0)
    alimentation.set_limite_courant(1, 0.2)
    alimentation.activer_sortie(1)
    time.sleep(1.5)

    port_serie.reset_input_buffer()
    port_serie.write(b"i")

    port_serie.timeout = 3                              
    reponse = port_serie.readline().decode().strip()    # "EEP:1"
    port_serie.timeout = 1

    resultat = int(reponse.split(":")[1]) if reponse.startswith("EEP:") else 0
    enregistrer_mesure(mesure=resultat, lim_inf=1, lim_sup=1, unite="")
    assert resultat == 1, f"Erreur EEPROM, recu : {reponse}"
    print(f"\n\033[32mEEPROM OK : {reponse}\033[0m")