import webbrowser
import pyautogui
from time import sleep

# abre o site
webbrowser.open('https://www.tiktok.com')
sleep(5)

# sequência de cliques
pyautogui.click(1235, 479, duration=2)
sleep(5)

pyautogui.click(1092, 434, duration=2)
sleep(5)

pyautogui.click(1295, 412, duration=2)
sleep(5)

pyautogui.click(1273, 451, duration=2)
sleep(2)

# digita o email
pyautogui.write('rafathomazpc@gmail.com', interval=0.05)
sleep(2)

# clica no campo de senha
pyautogui.click(1130, 502, duration=2)
sleep(2)

# digita a senha
pyautogui.write('Coxinha123@', interval=0.05)
sleep(2)

# botão de login
pyautogui.click(1236, 592, duration=2)
sleep(5)

# abre o perfil
webbrowser.open('https://www.tiktok.com/@carolbiazin')
sleep(5)

# clicar no conteúdo
pyautogui.click(1011, 672, duration=2)
sleep(3)

# clicar na borda antes do like
pyautogui.click(1463, 289, duration=2)
sleep(3)

# loop para verificar imagem e descer
while True:
    try:
        sleep(2)

        image = pyautogui.locateOnScreen('curtida.png', confidence=0.8)

        if image:
            print("Imagem encontrada!")
            
            # clicar no like
            pyautogui.click(1487, 267, duration=1)
            sleep(2)

            # descer vídeo
            pyautogui.press('down')

        else:
            print("Imagem não encontrada, descendo...")
            pyautogui.press('down')

    except Exception as e:
        print("Erro:", e)
        pyautogui.press('down')