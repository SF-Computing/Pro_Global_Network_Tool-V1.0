import os
import platform
import subprocess

def quick_ping(host):
    # Parameter für Ping je nach Betriebssystem (-n für Windows, -c für Linux/Mac)
    param = '-n' if platform.system().lower() == 'windows' else '-c'
    command = ['ping', param, '1', host]
    
    return subprocess.call(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) == 0