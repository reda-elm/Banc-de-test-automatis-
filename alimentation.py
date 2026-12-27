#!/usr/bin/env python3
# -*- coding: utf-8 -*-

## Pilote de base fourni par le cours

"""
NomFichier: alimentation.py
Description:
    Classe representant la source d'alimentation SPD3303X-E.
"""

import pyvisa

class Alimentation:
    """Source d'alimentation SPD3303X-E."""

    def __init__(self):
        self._address = 'TCPIP::10.11.13.200::INSTR'   # Source d'alimentation SPD3303X-E
        self._rm = pyvisa.ResourceManager()
        self._instrument = self._rm.open_resource(self._address)
        self._instrument.timeout = 5000  # Timeout en millisecondes

    def write(self, command):
        self._instrument.write(command)
        self.query("*OPC?")  # Attendre que l'opération soit terminée

    def query(self, command):
        return self._instrument.query(command)

    def reset(self):
        self.write("*RST")
        self.write("*CLS")  # Clear status

    def close(self):
        """Ferme proprement la session de l'appareil."""
        if self._instrument:
            self._instrument.close()

    def identifier(self):
        return self.query("*IDN?")

    def set_tension(self, canal, volts):
        self.write(f"CH{canal}:VOLTage {volts}")

    def set_limite_courant(self, canal, amps):
        self.write(f"CH{canal}:CURRent {amps}")

    def activer_sortie(self, canal):
        self.write(f"OUTP CH{canal},ON")

    def desactiver_sortie(self, canal):
        self.write(f"OUTP CH{canal},OFF")

    def mesurer_tension(self, canal):
        return float(self.query(f"MEAS:VOLT? CH{canal}"))

    def mesurer_courant(self, canal):
        return float(self.query(f"MEAS:CURR? CH{canal}"))
