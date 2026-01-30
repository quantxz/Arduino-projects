import serial
import os
#falta conectar no banco de dados e buscar de la o executavel do programa, ao invés de colocar o caminho para ele hard coded
ser = serial.Serial('COM3', 9600, timeout=1)
while True:
    if ser.in_waiting:
        botao = ser.readline().decode().strip()

        if botao == 'Botao 1 pressionado!':
            os.startfile("whatsapp:")

        elif botao == 'Botao 2 pressionado!':
            os.system(
                r'"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe" --incognito'
            )

        elif botao == 'Botao 1 pressionado!':
             os.startfile(r"E:\steam\steam.exe")

        elif botao == 'Botao 1 pressionado!':
            print("Botão 4 pressionado")
