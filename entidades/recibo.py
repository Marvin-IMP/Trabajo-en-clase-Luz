from datetime import datetime
from entidades.tarifas import Tarifa

class Recibo:
    def __init__(self,cliente: str, fecha:datetime.now, tarifas: Tarifa, 
                 consumo_actual: float, consumo_anterior: float):
        self.cliente = cliente
        self.fecha = fecha
        self.tarifas = tarifas
        self.consumo_actual = consumo_actual
        self.consumo_anterior = consumo_anterior
    def calcular(self):
        if self.tarifas == Tarifa.RESIDENCIAL:
            precio = 13
        elif self.tarifas == Tarifa.NEGOCIOS:
            precio = 25
        elif self.tarifas == Tarifa.EMPRESARIAL:
            precio = 40
        else:
            precio = 0
        diferencia = self.consumo_actual - self.consumo_anterior
        total = diferencia * precio
        return total
    
    #def tarifa(self):
    #    if self.tarifas == Tarifa.RESIDENCIAL:
     #       return self.calcular
      #  elif self.tarifas == Tarifa.NEGOCIOS:
       #     return self.calcular
        #elif self.tarifas == Tarifa.EMPRESARIAL:
         #   return self.calcular