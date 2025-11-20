import tkinter as tk
#from tkinter import Tk, Canvas, Entry, Text, Button, PhotoImage
from customtkinter import *
#Imagenes
from util.util_imagenes import *
#from PIL import ImageTk,Image
#Configuraciones
from config import *
#from tkinter import ttk
#Limpiart
from modules.clean import *
#sub-menu

import threading
import time
#INICIO DE PANTALLA






def inicio(self):
    self.count1=0
    self.count2=0
    
    # variable menu_activo
    self.Menu_activo = None

    # Contenedor principal (cuerpo)


    self.bt_r=CTkButton(self,text="Reset",command= lambda: reset(self),font=("Arial",20))
    self.bt_r.pack(side=TOP)

    self.contenedor1 = tk.Frame(self, bg=config.COLOR_CUERPO_PRINCIPAL, width=300, height=300)
    self.contenedor1.pack(side=tk.RIGHT, fill="both", expand=True, anchor="center")

    self.contenedor2 = tk.Frame(self, bg=config.COLOR_CUERPO_PRINCIPAL, width=300, height=300)
    self.contenedor2.pack(side=tk.RIGHT, fill="both", expand=True, anchor="center")

    self.p1=CTkLabel(self.contenedor2,text="Dylan",font=("Arial",50))
    self.p1.pack(side=TOP)

    self.p1=CTkLabel(self.contenedor1,text="La Alexias",font=("Arial",50))
    self.p1.pack(side=TOP)

    self.bt_1=CTkButton(self.contenedor1,text=self.count1,command= lambda: sumar(self,self.bt_1,"c1"),font=("Arial",50))
    self.bt_1.pack(side=TOP)

    

    self.bt_2=CTkButton(self.contenedor2,text=self.count2,command= lambda: sumar(self,self.bt_2,"c2"),font=("Arial",50))
    self.bt_2.pack(side=TOP)

    


def sumar(self,w,c):
    if c=="c1":
        self.count1+=1
        w.configure(text=self.count1)
    else:
        self.count2+=1
        w.configure(text=self.count2)
    
    self.update()


    
def reset(self):
    self.count1=0
    self.count2=0
    self.bt_1.configure(text=self.count1)
    self.bt_2.configure(text=self.count2)
    self.update()



