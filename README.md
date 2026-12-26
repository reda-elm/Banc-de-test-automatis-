# Banc-de-test-automatisé
Banc de test automatisé pour valider une carte d'alimentation DC STM32 sans déplacer la sonde d'oscilloscope. Utilise pytest pour piloter des instruments Siglent (PyVISA/SCPI), un Arduino avec un multiplexeur 4×16 sur une fixture à pogo pins, et génère automatiquement les rapports HTML et CSV.


# Banc de test automatisé 

Projet final du cours **Automatisation de tests (243-54A-MO)** 

Ce banc teste automatiquement une carte d'alimentation linéaire programmable sans avoir à déplacer les sondes à la main. La carte est posée sur une fixture à pogo pins imprimée en 3D et un multiplexeur envoie chaque point de test vers l'oscilloscope.

<p align="center">
  <img width="48%" alt="PCB sur la fixture" src="https://github.com/user-attachments/assets/f21ab96c-57a1-47de-8979-a0f1a2a514ff" />
  <img width="48%" alt="Fixture à pogo pins" src="https://github.com/user-attachments/assets/d641191a-23a9-42e2-ae49-ae5d6876483e" />
</p>

## Matériel et outils

- **Instruments Siglent** : alimentation `SPD3303X-E`, oscilloscope `SDS2104X Plus` et générateur `SDG1032X` (pour vérifier le banc)
- **Commutation et simulation** : **Arduino Mega 2560** + multiplexeur analogique **CD74HC4067** (4×16)
- **Fixture** : plaque imprimée en 3D avec **16 pogo pins**, et diviseurs ÷3 pour les tensions > 5 V
- **Logiciel** : Python, `pytest`, `pytest-html`, PyVISA/SCPI, PySerial

## Structure du projet

- `conftest.py` : initialisation/coupure sécurisée des instruments, port série et génération des rapports HTML et CSV
- `tests/testPyTest/` : séquence de test complète de la carte (alimentation, régulateurs, PWM, courant, encodeur, I2C/EEPROM et UID)
- `tests/verif_banc/` : tests rapides pour valider le banc avant de lancer une carte
- `Arduino/MUX_PROJETFINAL.ino` : commande du multiplexeur et simulation de l'encodeur en quadrature
- `drivers/sauvegarde_csv.py` et `drivers/boardInfos.py` : suivi des cartes et journalisation des mesures

## Résultat

Sur la carte testée en validation finale, la séquence complète a réussi **17/17 tests en ~2 min 20**, avec génération automatique du rapport HTML et sauvegarde des résultats en CSV.
