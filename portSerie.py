#!/usr/bin/env python3
# -*- coding: utf-8 -*-

## Pilote de base fourni par le cours

"""
NomFichier: portSerie.py
Description:
    Classe permettant de communiquer avec un port série.
"""

# --- Configuration du port série ---
# Sous Windows : 'COM3', 'COM4', etc.
# Sous Linux/Mac : '/dev/ttyUSB0', '/dev/tty.usbserial-xxx', etc.
PORT_SERIE = "COM32"
BAUDRATE = 115200  # Vitesse de communication

import serial

class PortSerie:

    def __init__(self):
        self._instrument = serial.Serial(PORT_SERIE, BAUDRATE, timeout=5)  # Timeout en secondes
        self._instrument.flushInput()
        self._instrument.flushOutput()
        self._instrument.reset_input_buffer()
        self._instrument.reset_output_buffer()

    def flush(self):
        self._instrument.flushInput()
        self._instrument.flushOutput()
        self._instrument.reset_input_buffer()
        self._instrument.reset_output_buffer()

    def write(self, command):
        self._instrument.write(command.encode("utf-8"))

    def read(self):
        return self._instrument.readline().decode("utf-8", errors="ignore")

    def close(self):
        """Ferme proprement la session de l'appareil."""
        if self._instrument:
            self._instrument.close()
