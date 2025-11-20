import tkinter as tk
from tkinter import Tk, Canvas, Entry, Text, Button, PhotoImage
import customtkinter as ctk
from modules.Inicio import *
from util.util_centrar_ventana import *
from tkinter import ttk
from modules.clean import *
import json
import os


class Ventana(tk.Tk):
    def __init__(self):
        super().__init__()        
        self.geometry("1200x700")
        
        self.title("Sistem_Register")
        self.configure(bg=config.COLOR_CUERPO_PRINCIPAL)
        w, h = 1200, 700        
        centrar_ventana(self, w, h)
        self.minsize(1200, 700)
        self.update_idletasks()
        self.ancho_ventana = self.winfo_width()
        self.alto_ventana = self.winfo_height()
        self.user_name=None
        self.stock_alerta_mostrada = False
        #variables tarjetas
        self.level=None
      
        #color de la tabla
        
        #abrir archivos de tarjetas



    

if __name__== "__main__":
    ventana = Ventana()   
    inicio(ventana)
    
    ventana.mainloop()

    