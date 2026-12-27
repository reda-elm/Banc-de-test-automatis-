#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import platform

class BoardInfos:
    def __init__(self):
        # On initialise tout à vide pour éviter les fausses validations
        self.numero_serie = ""
        self.nom_operateur = ""
        self.numero_poste = platform.node()  
        self.UUID = ""

    # --- Numéro de série ---
    def set_numero_serie(self, numero_serie):
        self.numero_serie = numero_serie

    def get_numero_serie(self):
        return self.numero_serie
    
    # --- Nom opérateur ---
    def set_nom_operateur(self, nom_operateur):
        self.nom_operateur = nom_operateur

    def get_nom_operateur(self):
        return self.nom_operateur

    #  Numéro de poste 
    def get_numero_poste(self):
        return self.numero_poste
    
    # -UUID 
    def set_UUID(self, UUID):
        self.UUID = UUID
        
    def get_UUID(self):
        return self.UUID