# Nombre : Ortega Plaza Diego
# Matricula: 2403230009
#Grupo: 05IDPRMA

from p5 import *
from classes.clases import *
from models.models import Ventana

MAX_WIDTH = 800
MAX_HEIGHT = 700
ventana = None

def setup():
    global ventana
    size(MAX_WIDTH, MAX_HEIGHT)
    ventana = Ventana()
    

def draw():
    background(220)
    ventana.dibujar()



run()