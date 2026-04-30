import streamlit as st

st.set_page_config(page_title="SmartSysGuide PRO", layout="wide")
st.title("🧠 SmartSysGuide PRO – Assistenz für Quereinsteiger im IT-Support")

# Tabs definieren
tabs = st.tabs([
    "Netzwerk & Sicherheit",
    "Microsoft 365, Azure & AD",
    "VMware / Virtualisierung",
    "MDM (Intune & Autopilot)",
    "Windows Server & Monitoring",
    "Kunden-Support Assistent",
    "Benutzer & Rechteverwaltung",
    "Netzwerktechnologien",
    "CSV, XML & JSON Grundlagen"
])

### MODUL 1 – Netzwerk & Sicherheit ###
with tabs[0]:
    st.header("🌐 Netzwerk & Sicherheit")
    st.markdown("""
    **Inhalte:**
    - Grundlagen: IP-Adresse, Subnetz, Gateway
    - Sicherheit: Firewall, Antivirus, DLP
    - Tools: ipconfig, ping, tracert, nslookup
    - Troubleshooting von Verbindungsproblemen (inkl. VPN)
    """)

### MODUL 2 – Microsoft 365, Azure, AD ###
with tabs[1]:
    st.header("☁️ Microsoft 365, Azure & Active Directory")
    st.markdown("""
    - Benutzerverwaltung in AD + Gruppenrichtlinien (GPO)
    - Microsoft Teams, SharePoint, OneDrive & Exchange
    - Azure-Zugriffe, MFA, Conditional Access
    """)

### MODUL 3 – VMware / Virtualisierung ###
with tabs[2]:
    st.header("💻 VMware / Virtualisierung")
    st.markdown("""
    - Installation von ESXi & vCenter (inkl. ISO & WebGUI)
    - VM anlegen, Snapshots, Datastores
    - vSwitches & Portgruppen konfigurieren
    - Windows Server auf VM installieren
    """)

### MODUL 4 – MDM (Intune & Autopilot) ###
with tabs[3]:
    st.header("📱 Mobile Device Management (MDM)")
    st.markdown("""
    - Geräte-Compliance & App-Verteilung
    - BYOD vs. COBO Szenarien
    - Troubleshooting: z. B. "Gerät nicht compliant"
    """)

### MODUL 5 – Windows Server & Monitoring ###
with tabs[4]:
    st.header("🖥️ Windows Server & Netzwerk-Monitoring")
    st.markdown("""
    - Schritt-für-Schritt: Windows Server Installation
    - Rollen & Features verwalten
    - Rechteverwaltung & Gruppen
    - Ereignisanzeige, Performance Monitor, SNMP
    """)

### MODUL 6 – Kunden-Support Assistent ###
with tabs[5]:
    st.header("🤝 Kunden-Support Assistent")
    eingabe = st.text_input("Kundenproblem eingeben")
    if eingabe:
        if "drucker" in eingabe.lower():
            st.markdown("""
            **🔧 Lösung: Druckerprobleme**
            1. Ist der Drucker eingeschaltet?
            2. Kabelverbindung prüfen / WLAN aktiv?
            3. Druckertreiber aktuell? Ggf. neu installieren
            4. Warteschlange leeren: `services.msc` → Druckwarteschlange
            """)
        elif "vpn" in eingabe.lower():
            st.markdown("""
            **🔧 Lösung: VPN-Probleme**
            1. Internetverbindung prüfen
            2. VPN-Zugangsdaten korrekt?
            3. Firewall/Antivirus blockiert VPN?
            4. Protokoll prüfen: IKEv2, SSTP, OpenVPN
            """)
        else:
            st.info("Noch keine passende Lösung erkannt. Bitte präziser eingeben oder Thema ergänzen.")

### MODUL 7 – Benutzer- & Rechteverwaltung (AD & Exchange) ###
with tabs[6]:
    st.header("👤 Benutzer & Rechteverwaltung")
    st.markdown("""
    - Benutzer anlegen & verwalten in AD
    - Gruppenrichtlinien (GPO) anwenden
    - Exchange: Postfachberechtigungen, Weiterleitungen
    - Passwortregeln, Kontosperrung & Auditierung
    """)

### MODUL 8 – Netzwerktechnologien & Systempflege ###
with tabs[7]:
    st.header("🔌 Netzwerktechnologien & Qualitätssicherung")
    st.markdown("""
    - Grundlagen: DNS, DHCP, TCP/IP, Subnetting
    - Konfigurationsänderungen dokumentieren
    - Teamarbeit & strukturierte Fehleranalyse
    - Tools: Wireshark, PingPlotter, SNMP-Traps
    """)

### MODUL 9 – Grundlagen: CSV, XML & JSON ###
with tabs[8]:
    st.header("📂 CSV, XML & JSON Grundlagen")
    thema9 = st.selectbox("Welches Format möchtest du lernen?", [
        "CSV – Kommagetrennte Werte",
        "XML – Extensible Markup Language",
        "JSON – JavaScript Object Notation"
    ])

    if thema9 == "CSV – Kommagetrennte Werte":
        st.markdown("""
        ### 🧾 CSV Grundlagen
        - CSV-Dateien bestehen aus Textdaten, getrennt durch Kommata
        - Verwendung z. B. für Benutzerimporte in AD, M365, oder Tools
        - Öffnen mit Excel, Notepad++ oder Programmiersprachen (z. B. Python)
        - Beispiel:
          ```csv
          Name,Vorname,E-Mail
          Müller,Max,max.mueller@example.com
          ```
        - Tools: Excel, PowerShell (`Import-Csv`), Python (`csv`-Modul)
        """)

    elif thema9 == "XML – Extensible Markup Language":
        st.markdown("""
        ### 🗂️ XML Grundlagen
        - Strukturierte Textdaten, häufig in Konfigurationen und Schnittstellen
        - Tag-basiertes Format, z. B.:
          ```xml
          <user>
            <name>Max</name>
            <email>max@example.com</email>
          </user>
          ```
        - Verwendung z. B. bei Windows-Konfiguration, SCCM, Intune
        - Tools: Notepad++, Visual Studio Code, PowerShell (`Select-Xml`)
        """)

    elif thema9 == "JSON – JavaScript Object Notation":
        st.markdown("""
        ### 🧬 JSON Grundlagen
        - Sehr häufiges Datenformat für APIs, Cloud-Dienste & Intune
        - Beispiel:
          ```json
          {
            "name": "Max",
            "email": "max@example.com"
          }
          ```
        - Kompatibel mit fast allen modernen Systemen (M365, Azure, Web-APIs)
        - Tools: Visual Studio Code, jq, PowerShell (`ConvertFrom-Json`)
        """)
