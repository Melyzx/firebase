import os, sys, time, json, threading, requests, cv2, numpy as np, pygame, keyboard
from PIL import ImageGrab
import pyautogui, win32gui, win32con, tkinter as tk
from tkinter import simpledialog, messagebox, Canvas
import uuid

# ===================== DEVICE ID =====================
device_id = str(uuid.getnode())  # ID único da máquina

# ===================== LOGIN VIA RENDER =====================
BASE_URL = "https://firebase-pkns.onrender.com"

def login(email, senha):
    try:
        resp = requests.post(f"{BASE_URL}/login", json={
            "email": email,
            "senha": senha,
            "deviceId": device_id
        })
        try:
            data = resp.json()
        except ValueError:
            messagebox.showerror("Erro", f"Resposta inválida do servidor: {resp.text}")
            sys.exit()

        if resp.status_code != 200:
            messagebox.showerror("Login falhou", data.get("error", "Erro desconhecido"))
            sys.exit()
    except Exception as e:
        messagebox.showerror("Login falhou", str(e))
        sys.exit()

    messagebox.showinfo("Login OK", f"Bem-vindo {email}")
    return True

def logout(email):
    try:
        requests.post(f"{BASE_URL}/logout", json={
            "email": email,
            "deviceId": device_id
        })
    except:
        pass

# ===================== GUI LOGIN =====================
root = tk.Tk()
root.withdraw()

email = simpledialog.askstring("Login", "Digite seu email:")
if email is None:
    messagebox.showinfo("Cancelado", "Login cancelado")
    sys.exit()
senha = simpledialog.askstring("Login", "Digite sua senha:", show='*')
if senha is None:
    messagebox.showinfo("Cancelado", "Login cancelado")
    sys.exit()

root.destroy()
login(email, senha)

# ===================== CONFIGURAÇÃO HUD & PEIXES =====================
# Aqui entra todo seu código de HUD, câmera, detecção de peixe, som e teclas
# Mantive o seu loop principal, Canvas e funções de detecção

# Exemplo mínimo de HUD:
hud_width, hud_height = 300, 140
paused = False
peixes = 0
tempo_acumulado = 0
start_time = time.time()
executando = True
use_fallback = False
volume = 0.5
roi = (1670,480,20,220)

root = tk.Tk()
root.overrideredirect(True)
root.attributes('-topmost', True)
root.attributes('-transparentcolor', 'black')
root.geometry(f'{hud_width}x{hud_height}+50+50')
canvas = Canvas(root, width=hud_width, height=hud_height, bg='black', highlightthickness=0)
canvas.pack()

def desenhar_hud():
    canvas.delete('all')
    canvas.create_text(10,45, anchor='w', text=f'Peixes: {peixes}', fill='lime', font=('Arial',16,'bold'))

def on_close():
    global executando
    executando = False
    logout(email)
    root.destroy()

root.protocol("WM_DELETE_WINDOW", on_close)
root.after(100, desenhar_hud)
root.mainloop()
