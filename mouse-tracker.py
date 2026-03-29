import pyautogui


try:
    while True:
        x, y = pyautogui.position()
        print(f"Mouse position: ({x}, {y})")
except KeyboardInterrupt:
    print("Mouse tracking stopped.")