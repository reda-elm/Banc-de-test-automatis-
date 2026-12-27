#!/usr/bin/env python3
# -*- coding: utf-8 -*-

## Pilote de base fourni par le cours

"""
NomFichier: oscilloscope.py
Description:
    Classe representant l'oscilloscope.
"""
import time
import traceback
import pyvisa
from pint import UnitRegistry
from pint.errors import PintError
ureg = UnitRegistry()

class Oscilloscope:
    """Oscilloscope."""

    def __init__(self):
        self._address = 'TCPIP::10.11.13.202::INSTR' # Oscilloscope SDS2104X Plus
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

    # Ajouter ici les commandes SCPI propres a l'oscilloscope

    def activer_canal(self, canal):
        self.write(f"C{canal}:TRACE ON")

    # Regler l'echelle verticale sur un canal de l'oscilloscope
    def set_echelle_verticale(self, canal, volts_par_div):
        self.write(f"CHAN{canal}:SCAL {volts_par_div}")

    def set_echelle_horizontale(self, temps_par_div):
        self.write(f"TIM:SCAL {temps_par_div}")

    def set_probe_attenuation(self, canal, attenuation):
        self.write(f"CHAN{canal}:PROB VAL,{attenuation}")

    def mesurer(self, mesure, canal):
        # Configure la mesure
        self.write(f"MEAS ON")
        self.write(f"MEAS:MODE:SIMP")
        self.write(f"MEAS:SIMP:CLE")
        self.write(f"MEAS:SIMP:ITEM {mesure},ON")
        self.write(f"MEAS:SIMP:SOUR C{canal}")
        
        time.sleep(1)  # Attendre pour que la configuration prenne effet

        # Lit la valeur
        mesureString = self.query(f"MEAS:SIMP:VAL? {mesure}")
        print(f"Mesure brute : {mesure}  = {mesureString}")
        try:
            mesure = ureg(mesureString)
            return float(mesure.magnitude)  # Retourne la valeur
        except Exception as e:
            print(f"Erreur lors de la conversion de la mesure : {mesure} : Lecture de l'instrument ({mesureString!r}) : {e}")
            return None

    def desactiver_canal(self, canal):
        self.write(f"C{canal}:TRACE OFF")

    def set_trigger_source(self, canal):
        self.write(f"TRIG:EDGE:SOUR C{canal}")
        
    def  set_offset_verticale(self, canal, offset):
        self.write(f"CHAN{canal}:OFFS {offset}")
        