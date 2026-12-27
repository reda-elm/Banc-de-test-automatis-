import pytest
import os
import time
import serial
from pytest_metadata.plugin import metadata_key
from drivers.sauvegarde_csv import GestionnaireCSV

from drivers.alimentation import Alimentation
from drivers.oscilloscope import Oscilloscope
from drivers.generateur import Generateur
from drivers.portSerie import PortSerie
from drivers.boardInfos import BoardInfos

## fourni par le cours

# Instance partagée pendant toute la session de test
carte_globale = BoardInfos()
gestionnaire_csv = GestionnaireCSV()


# Initialise l'alimentation une fois pour la session et coupe les sorties à la fin
@pytest.fixture(scope="session")
def alimentation():
    print("Initializing Alimentation fixture")
    supply = Alimentation()
    supply.reset()
    yield supply

    print("Closing Alimentation fixture")
    supply.desactiver_sortie(1)
    supply.desactiver_sortie(2)
    supply.desactiver_sortie(3)
    supply.close()


# Initialise l'oscilloscope pour la session et le ferme à la fin
@pytest.fixture(scope="session")
def scope():
    print("Initializing Oscilloscope fixture")
    scope = Oscilloscope()
    scope.reset()
    yield scope

    print("Closing Oscilloscope fixture")
    scope.close()


# Initialise le générateur et coupe ses sorties à la fin de la session
@pytest.fixture(scope="session")
def generateur():
    print("Initializing Generateur fixture")
    gen = Generateur()
    gen.reset()
    yield gen

    gen.desactiver_sortie(1)
    gen.desactiver_sortie(2)
    print("Closing Generateur fixture")
    gen.close()


# Ouvre le port série via le pilote PortSerie
@pytest.fixture(scope="session")
def port_serie():
    print("Initializing PortSerie fixture")
    port = PortSerie()
    yield port

    print("Closing PortSerie fixture")
    port.close()

##################################################################################AJOUTS#######################################################################################


# Ouvre l'Arduino qui contrôle le MUX et expose une fonction pour choisir le canal
@pytest.fixture(scope="session")
def select_mux():
    arduino = serial.Serial(port="COM27", baudrate=115200, timeout=1)
    time.sleep(2)  # L'ouverture du port redémarre l'Arduino

    def _select(canal):
        arduino.reset_input_buffer()
        arduino.write(f"M{canal}\n".encode())
        time.sleep(0.2)

    _select.port = arduino  # Réutilisé pour la simulation d'encodeur
    yield _select

    arduino.close()


# Ouvre la liaison série avec le STM32 (remplace la fixture port_serie ci-dessus)
@pytest.fixture(scope="session")
def port_serie():
    stm = serial.Serial(port="COM15", baudrate=115200, timeout=1)
    time.sleep(0.5)
    yield stm
    stm.close()


# Retourne l'instance partagée contenant les infos de la carte
@pytest.fixture(scope="session")
def boardInfos():
    return carte_globale


# Définit le titre du rapport HTML
def pytest_html_report_title(report):
    report.title = "Rapport pour le PCB alimentation"


# Ajoute les métadonnées de la carte dans le rapport HTML avant sa génération
@pytest.hookimpl(tryfirst=True)
def pytest_sessionfinish(session, exitstatus):
    meta = session.config.stash[metadata_key]
    meta["Nom de l'opérateur"] = carte_globale.get_nom_operateur()
    meta["Numéro de série"] = carte_globale.get_numero_serie()
    meta["UUID"] = carte_globale.get_UUID()
    meta["Poste de test"] = carte_globale.get_numero_poste()


# Permet à un test de sauvegarder sa mesure et ses limites pour l'export CSV
@pytest.fixture
def enregistrer_mesure(request):
    def _enregistrer(mesure, lim_inf="", lim_sup="", unite=""):
        request.node._mesure_csv = {
            "lim_inf": lim_inf,
            "lim_sup": lim_sup,
            "mesure": mesure,
            "unite": unite,
        }
    return _enregistrer


# Enregistre automatiquement une ligne dans le CSV après chaque exécution de test
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call":
        donnees = getattr(item, "_mesure_csv", {})
        gestionnaire_csv.enregistrer(
            numero_serie=carte_globale.get_numero_serie(),
            id_test=item.nodeid,
            nom_test=item.name,
            lim_inf=donnees.get("lim_inf", ""),
            lim_sup=donnees.get("lim_sup", ""),
            mesure=donnees.get("mesure", ""),
            unite=donnees.get("unite", ""),
            resultat="PASS" if report.passed else "FAIL",
            uid_cpu=carte_globale.get_UUID(),
            operateur=carte_globale.get_nom_operateur(),
            poste=carte_globale.get_numero_poste(),
        )
