# Test pour vérifier l'affichage des messages sur la console

# python -m pytest ".\tests\testPyTest\test_0_saisieNumeroSerie.py" --html=rapport.html --self-contained-html -s
#serie=0027

import time


def test(boardInfos, port_serie):

    
    boardInfos.set_numero_serie(input("Entrer le numéro de série : "))
    print(f"Numéro de série de l'unité en test : {boardInfos.get_numero_serie()}")
    assert boardInfos.get_numero_serie() != ""

    
    boardInfos.set_nom_operateur(input("Entrer le nom de l'operateur : "))
    print(f"Nom de l'operateur en test : {boardInfos.get_nom_operateur()}")
    assert boardInfos.get_nom_operateur() != ""

    
    print(f"Poste de test : {boardInfos.get_numero_poste()}")
    assert boardInfos.get_numero_poste() != ""

    port_serie.reset_input_buffer()
    port_serie.write(b"u")
    time.sleep(0.2)
    UUID = port_serie.readline().decode().strip()
    boardInfos.set_UUID(UUID)

    print(f"Numéro UUID en test : {boardInfos.get_UUID()}")
    assert boardInfos.get_UUID() != ""