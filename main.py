import sys
import os
import threading
from tkinter import *
from tkinter import ttk, messagebox

# --- EXE-STABILITÄTS-FIX ---
if sys.stdout is None:
    sys.stdout = open(os.devnull, "w")
if sys.stderr is None:
    sys.stderr = open(os.devnull, "w")

# --- IMPORTE DER EIGENEN DATEIEN ---
try:
    from bandwidth import speedtest_task 
    from ip_tools import IPTools
    from public_ip import get_public_ip
    from portscan import scan_ports
except ImportError as e:
    print(f"Fehler beim Laden der Module: {e}")

# --- LOGIK FUNKTIONEN ---

def analyze_ip():
    try:
        # Nutzt die Funktion aus ip_tools.py
        result = IPTools.analyze_private_ipv4(entry_ip.get().strip())
        result_var.set(
            f"🌐 Netz: {result['network']}/{result['cidr']}\n"
            f"📝 Maske: {result['subnet_mask']}\n"
            f"🚪 Gateway: {result['gateway']}\n"
            f"🔒 Privat: {'Ja' if result.get('is_private') else 'Nein'}"
        )
    except Exception as e:
        messagebox.showerror("Fehler", f"Analyse fehlgeschlagen: {e}")

def show_public_ip():
    public_ip_var.set("⏳ Rufe ab...")
    def run():
        try:
            ip = get_public_ip()
            public_ip_var.set(f"Deine IP: {ip}")
        except Exception as e:
            messagebox.showerror("Fehler", str(e))
            public_ip_var.set("❌ Fehler")
    threading.Thread(target=run, daemon=True).start()

def start_regional_speedtest(region_name, s_id):
    progress_bar.start(10)
    speed_var.set(f"⏳ Test ({region_name}) läuft...")
    ping_label.config(text="Messung...", fg="black")
    
    thread = threading.Thread(target=speed_logic, args=(s_id, region_name), daemon=True)
    thread.start()

def speed_logic(s_id, region):
    try:
        # Empfängt d, u, p aus der neuen bandwidth.py
        d, u, p = speedtest_task(s_id) 
        
        # Farblogik für Ping
        if p < 35:
            p_color = "#28a745" # Grün
        elif p < 100:
            p_color = "#fd7e14" # Orange
        else:
            p_color = "#dc3545" # Rot
            
        speed_var.set(f"✅ {region} fertig!\n⬇️ {d} Mbit/s | ⬆️ {u} Mbit/s")
        ping_label.config(text=f"🚀 Latenz: {p} ms", fg=p_color)
        
    except Exception as e:
        messagebox.showerror("Speedtest Fehler", f"Region {region} fehlgeschlagen:\n{e}")
        speed_var.set("❌ Fehler")
    finally:
        progress_bar.stop()

def run_portscan():
    target = entry_port_ip.get()
    common_ports = [21, 22, 23, 25, 53, 80, 110, 143, 443, 3389]
    port_result_var.set("🔍 Scanne Ports...")
    
    def scan_thread():
        try:
            open_p = scan_ports(target, common_ports)
            if open_p:
                port_result_var.set(f"🔓 Offene Ports:\n{', '.join(map(str, open_p))}")
            else:
                port_result_var.set("🔒 Keine offenen Ports gefunden.")
        except Exception as e:
            messagebox.showerror("Fehler", str(e))
    
    threading.Thread(target=scan_thread, daemon=True).start()

# --- GUI ENTWURF ---
root = Tk()
root.title("🚀 Pro Global Network Tool v1.01")
root.geometry("500x700")
root.configure(bg="#f0f2f5")

style = ttk.Style()
style.theme_use('clam')
style.configure("TNotebook", background="#f0f2f5", padding=5)
style.configure("TFrame", background="white")
style.configure("TButton", font=("Segoe UI", 10))

notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=15, pady=15)

# --- TAB 1: IP Analyse ---
tab_ip = Frame(notebook, bg="white")
notebook.add(tab_ip, text=" 🔍 IP Analyse ")

Label(tab_ip, text="Private IPv4 analysieren", font=("Segoe UI", 14, "bold"), bg="white").pack(pady=20)
entry_ip = ttk.Entry(tab_ip, font=("Consolas", 11), justify="center")
entry_ip.insert(0, "192.168.178.1")
entry_ip.pack(pady=5)

ttk.Button(tab_ip, text="Analyse starten", command=analyze_ip).pack(pady=10)

result_var = StringVar(value="Ergebnis erscheint hier...")
Label(tab_ip, textvariable=result_var, font=("Segoe UI", 11), bg="white", justify=LEFT, relief="flat").pack(pady=30)

# --- TAB 2: Öffentliche IP ---
tab_pub = Frame(notebook, bg="white")
notebook.add(tab_pub, text=" 🌍 Public IP ")

Label(tab_pub, text="Deine Adresse im Web", font=("Segoe UI", 14, "bold"), bg="white").pack(pady=20)
public_ip_var = StringVar(value="Klicke zum Abfragen")
Label(tab_pub, textvariable=public_ip_var, font=("Consolas", 16), fg="#0078d4", bg="white").pack(pady=20)
ttk.Button(tab_pub, text="IP jetzt abrufen", command=show_public_ip).pack(pady=20)

# --- TAB 3: Bandbreite (Speedtest) ---
tab_speed = Frame(notebook, bg="white")
notebook.add(tab_speed, text=" 📶 Speedtest ")

Label(tab_speed, text="Internet Geschwindigkeit", font=("Segoe UI", 14, "bold"), bg="white").pack(pady=15)

Label(tab_speed, text="Region wählen:", bg="white", font=("Segoe UI", 10)).pack()
ttk.Button(tab_speed, text="🇩🇪 Deutschland (Frankfurt)", command=lambda: start_regional_speedtest("DE", 32652)).pack(pady=5)
ttk.Button(tab_speed, text="🇺🇸 USA (New York)", command=lambda: start_regional_speedtest("USA", 1782)).pack(pady=5)
ttk.Button(tab_speed, text="🇯🇵 Asien (Tokio)", command=lambda: start_regional_speedtest("Asien", 28910)).pack(pady=5)

progress_bar = ttk.Progressbar(tab_speed, mode='indeterminate', length=350)
progress_bar.pack(pady=25)

ping_label = Label(tab_speed, text="", font=("Segoe UI", 14, "bold"), bg="white")
ping_label.pack(pady=5)

speed_var = StringVar(value="Bereit")
Label(tab_speed, textvariable=speed_var, font=("Segoe UI", 12), bg="white", justify=CENTER).pack(pady=5)

# --- TAB 4: PortScan ---
tab_scan = Frame(notebook, bg="white")
notebook.add(tab_scan, text=" 🛡️ PortScan ")

Label(tab_scan, text="Sicherheits-Check", font=("Segoe UI", 14, "bold"), bg="white").pack(pady=20)
entry_port_ip = ttk.Entry(tab_scan, font=("Consolas", 11), justify="center")
entry_port_ip.insert(0, "127.0.0.1")
entry_port_ip.pack(pady=5)

ttk.Button(tab_scan, text="Standard-Ports scannen", command=run_portscan).pack(pady=10)

port_result_var = StringVar(value="Ziel wählen und scannen")
Label(tab_scan, textvariable=port_result_var, font=("Segoe UI", 11), bg="white").pack(pady=20)

root.mainloop()