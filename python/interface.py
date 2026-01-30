import tkinter as tk
from tkinter import filedialog
import os
paths = []

#falta buscar no banco dedados se o caminho para o programa ja existe e se não existe inserir

def selecionar_exe(slot):
    exe = filedialog.askopenfilename(
        title=f"Selecione o aplicativo {slot}",
        filetypes=[("Executáveis", "*.exe")]
    )
    if exe:
        paths.append(exe)
        print(paths)

root = tk.Tk()
root.title("Seletor de Aplicativos")
root.geometry("300x200")

tk.Label(root, text="Escolha um aplicativo:").pack(pady=10)

for i in range(1, 5):
    btn = tk.Button(
        root,
        text=f"Selecionar App {i}",
        width=20,
        command=lambda i=i: selecionar_exe(i)
    )
    btn.pack(pady=5)




root.mainloop()
