from p5 import *
from classes.clases import *

class Ventana(Figura):
    
    def __init__(self):
        self.cadrado_base = Cuadrado(
            borde_color="#000000", borde_grosor=2,
            width=50, height=60,
            x=0, y=0,
            relleno="#E0E30B"
        )
        
        self.vidrio1 = Cuadrado(
            borde_color="#000000", borde_grosor=2,
            width=15, height=15,
            x=5, y=5,
            relleno="#45E30B"
        )
        self.vidrio2 = Cuadrado(
            borde_color="#000000", borde_grosor=2,
            width=15, height=15,
            x=30, y=5,
            relleno="#45E30B"
        )
        self.vidrio3 = Cuadrado(
            borde_color="#000000", borde_grosor=2,
            width=15, height=15,
            x=5, y=30,
            relleno="#45E30B"
        )
        self.vidrio4 = Cuadrado(
            borde_color="#000000", borde_grosor=2,
            width=15, height=15,
            x=30, y=30,
            relleno="#45E30B"
        )
        self.base = Cuadrado(
            borde_color="#000000", borde_grosor=2,
            width=50, height=10,
            x=0, y=50,
            relleno="#0BBFE3"
        )
        
        
    def dibujar(self):
        self.cadrado_base.dibujar()
        self.vidrio1.dibujar()
        self.vidrio2.dibujar()
        self.vidrio3.dibujar()
        self.vidrio4.dibujar()
        self.base.dibujar()