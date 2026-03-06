from entidades.recibo import Recibo
from entidades.cliente import Cliente
from entidades.tarifas import Tarifa
from datetime import datetime

print("Escribe su nombre")
cliente = input()

print("Escribe tu dirección")
direccion = input()

print("Escribe su numero de telefono")
telefono = input()

Cl1 = Cliente(cliente, direccion, telefono)

print("¿Cuál es su tipo de tarifa?")
for tarifas in Tarifa:
    print(f"{tarifas.name}-{tarifas.value}")
opcion = int(input())
tarifa = Tarifa(opcion)

print("Escribe su consumo anterior")
consumo_anterior = float(input())

print("Escribe su consumo actual")
consumo_actual = float(input())
R1 = Recibo(Cl1, datetime.now(), tarifa, consumo_actual, consumo_anterior)

print(R1.calcular())