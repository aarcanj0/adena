import keyboard
import time
import subprocess
import os
import glob

def encontrar_pasta_discord():

    try:
        base_path = os.path.join(os.environ['LOCALAPPDATA'], 'Discord')
        
        pastas_app = glob.glob(os.path.join(base_path, '*app*'))
        
        if pastas_app:
            pasta_discord = pastas_app[0]
            discord_exe = os.path.join(pasta_discord, 'Discord.exe')
            print(f"Pasta encontrada: {pasta_discord}")
            return discord_exe
        else:

            return None
        
    except Exception as e:

        return None

discord_path = encontrar_pasta_discord()
if discord_path is None:
    discord_path = os.path.join(os.environ['LOCALAPPDATA'], 'Discord', 'Update.exe')
    print(f"Usando fallback: {discord_path}")


while True:
    try:
        if keyboard.is_pressed('alt+d'):
            while keyboard.is_pressed('alt') or keyboard.is_pressed('d'):
                time.sleep(0.01)
            
            subprocess.run(['taskkill', '/F', '/IM', 'Discord.exe'])
            time.sleep(1)
            
            subprocess.run(['vccli.exe', '-install', '-branch', 'auto'])
            time.sleep(1)

            subprocess.Popen([discord_path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=subprocess.CREATE_NO_WINDOW)
            
            time.sleep(0.5)
        
        time.sleep(0.1) 
            
    except KeyboardInterrupt:
        continue
    except Exception as e:
        print(f"Erro: {e}")
        time.sleep(1)