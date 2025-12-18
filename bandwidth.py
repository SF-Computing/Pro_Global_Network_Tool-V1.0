import speedtest
import sys
import ssl

def speedtest_task(server_id=None):
    # SSL-Fix für die EXE
    ssl._create_default_https_context = ssl._create_unverified_context
    
    # EXE-Stabilität (kein fileno Fehler)
    if sys.stdout is None:
        class Dummy:
            def write(self, x): pass
            def flush(self): pass
            def fileno(self): return -1
        sys.stdout = Dummy()

    try:
        # Initialisierung ohne SSL-Zwang
        st = speedtest.Speedtest(secure=False)
        
        # Versuche Serverliste zu laden
        st.get_servers() 

        try:
            if server_id:
                # Versuche den spezifischen Server zu setzen
                st.get_servers([server_id])
                st.get_best_server()
            else:
                st.get_best_server()
        except Exception:
            # Falls NoMatchedServers auftritt: Wähle einfach den besten verfügbaren
            st.get_best_server()

        # Messung mit nur einem Thread (stabiler in EXEs)
        d = st.download(threads=1) / 10**6
        u = st.upload(threads=1) / 10**6
        p = st.results.ping 

        return round(d, 2), round(u, 2), round(p, 1)

    except Exception as e:
        # Jetzt geben wir den echten Fehlertext aus
        raise RuntimeError(f"{type(e).__name__}: {str(e)}")