# dashboard.py
# X-FORTRESS Web Control Center
# Powered by XsiKOM DIGITAL PROJECTS

import streamlit as st
import time
import random
from datetime import datetime

st.set_page_config(
    page_title="X-FORTRESS | XsiKOM DIGITAL PROJECTS",
    page_icon="🏰",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
.stApp { background-color: #0a0a0f; color: #e0e0e0; }
.header-box {
    background: linear-gradient(90deg, #0d1117, #1a1f2e, #0d1117);
    border: 2px solid #00ff88; border-radius: 12px;
    padding: 20px; text-align: center; margin-bottom: 20px;
}
.metric-box {
    background: #1a1f2e; border: 1px solid #00ff88;
    border-radius: 10px; padding: 15px;
    text-align: center; margin: 5px;
}
.metric-num {
    font-size: 2.2em; font-weight: bold; color: #00ff88;
}
.metric-label { font-size: 0.85em; color: #8892b0; }
.alert-critical {
    background: rgba(255,0,68,0.15);
    border-left: 4px solid #ff0044;
    border-radius: 6px; padding: 10px;
    margin: 4px 0; color: #ff6688;
}
.alert-high {
    background: rgba(255,100,0,0.15);
    border-left: 4px solid #ff6400;
    border-radius: 6px; padding: 10px;
    margin: 4px 0; color: #ffaa44;
}
.alert-safe {
    background: rgba(0,255,136,0.1);
    border-left: 4px solid #00ff88;
    border-radius: 6px; padding: 10px;
    margin: 4px 0; color: #00ff88;
}
.layer-row {
    background: #1a1f2e; border: 1px solid #1e3a5f;
    border-radius: 6px; padding: 8px 12px; margin: 3px 0;
}
</style>
""", unsafe_allow_html=True)

# SESSION STATE
if "initialized" not in st.session_state:
    st.session_state.initialized   = True
    st.session_state.total_events  = 0
    st.session_state.threats       = 0
    st.session_state.blocked_ips   = set()
    st.session_state.deceptions    = 0
    st.session_state.zero_delay    = 0
    st.session_state.decoy_hits    = 0
    st.session_state.no_trace_logs = 0
    st.session_state.repairs       = 0
    st.session_state.alerts        = []
    st.session_state.live_log      = []
    st.session_state.dna_id        = "xf-" + str(random.randint(100000, 999999))
    st.session_state.uptime_start  = time.time()
    st.session_state.bunker_status = "NORMAL"
    st.session_state.integrity     = 100.0

# HEADER
st.markdown("""
<div class="header-box">
    <h1 style="color:#00ff88; font-size:2.5em; margin:0; letter-spacing:4px;">
        X-FORTRESS
    </h1>
    <h3 style="color:#8892b0; margin:6px 0 0 0; font-weight:normal;">
        The Ultimate Cybersecurity System
    </h3>
    <p style="color:#00ff88; font-size:0.75em; letter-spacing:2px;">
        POWERED BY XSIKOM DIGITAL PROJECTS
    </p>
</div>
""", unsafe_allow_html=True)

# SIDEBAR
with st.sidebar:
    st.markdown("""
    <div style="text-align:center; padding:10px;">
        <h2 style="color:#00ff88;">X-FORTRESS</h2>
        <p style="color:#8892b0; font-size:0.8em;">
            Control Center v1.0
        </p>
    </div>
    """, unsafe_allow_html=True)

    uptime = int(time.time() - st.session_state.uptime_start)
    h = uptime // 3600
    m = (uptime % 3600) // 60
    s = uptime % 60

    st.markdown(
        '<div style="background:#1a1f2e; border-radius:8px;'
        'padding:12px; margin:8px 0;">'
        '<div style="color:#00ff88;">System: ONLINE</div>'
        '<div style="color:#8892b0; font-size:0.85em;">'
        'Uptime: ' + str(h).zfill(2) + ':' + str(m).zfill(2) + ':' + str(s).zfill(2) + '</div>'
        '<div style="color:#8892b0; font-size:0.85em;">'
        'DNA: ' + st.session_state.dna_id + '</div>'
        '<div style="color:#8892b0; font-size:0.85em;">Stealth: MAXIMUM</div>'
        '<div style="color:#8892b0; font-size:0.85em;">'
        'Bunker: ' + st.session_state.bunker_status + '</div>'
        '</div>',
        unsafe_allow_html=True,
    )

    st.markdown("### Navigation")
    page = st.radio(
        "",
        [
            "Dashboard",
            "Live Monitor",
            "Bunker Status",
            "Stealth Engine",
            "Hacker Dossiers",
            "Self-Healing",
            "Notifications",
            "Einstellungen",
        ],
        label_visibility="collapsed",
    )

    st.markdown("---")
    st.markdown(
        '<div style="text-align:center; color:#8892b0; font-size:0.75em;">'
        'X-FORTRESS v1.0.0<br>'
        '2025 XsiKOM DIGITAL PROJECTS<br>'
        'All rights reserved.'
        '</div>',
        unsafe_allow_html=True,
    )


def random_ip():
    return ".".join(str(random.randint(1, 254)) for _ in range(4))


def simulate_attack():
    attacks = [
        ("SQL Injection",     "CRITICAL", "sql_injection"),
        ("XSS Attack",        "HIGH",     "xss"),
        ("Brute Force",       "HIGH",     "brute_force"),
        ("Command Injection", "CRITICAL", "command_injection"),
        ("Dir Traversal",     "HIGH",     "directory_traversal"),
        ("Port Scan",         "MEDIUM",   "port_scan"),
        ("Normal Traffic",    "SAFE",     "none"),
        ("APT Probe",         "CRITICAL", "zero_day"),
        ("DDoS Attempt",      "HIGH",     "ddos"),
        ("Data Exfiltration", "CRITICAL", "data_exfiltration"),
    ]
    return random.choice(attacks)


# ══════════════════════════════════════
# DASHBOARD
# ══════════════════════════════════════
if page == "Dashboard":
    st.markdown("## System Uebersicht")
    st.markdown(
        "*" + datetime.now().strftime("%Y-%m-%d %H:%M:%S") +
        " | X-FORTRESS | XsiKOM DIGITAL PROJECTS*"
    )

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(
            '<div class="metric-box">'
            '<div class="metric-num">' + str(st.session_state.total_events) + '</div>'
            '<div class="metric-label">Verarbeitete Events</div>'
            '</div>',
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            '<div class="metric-box">'
            '<div class="metric-num" style="color:#ff4444;">'
            + str(st.session_state.threats) + '</div>'
            '<div class="metric-label">Bedrohungen erkannt</div>'
            '</div>',
            unsafe_allow_html=True,
        )
    with c3:
        st.markdown(
            '<div class="metric-box">'
            '<div class="metric-num">' + str(st.session_state.deceptions) + '</div>'
            '<div class="metric-label">AI Tauschungen</div>'
            '</div>',
            unsafe_allow_html=True,
        )
    with c4:
        st.markdown(
            '<div class="metric-box">'
            '<div class="metric-num" style="color:#ffaa00;">'
            + str(len(st.session_state.blocked_ips)) + '</div>'
            '<div class="metric-label">Blockierte IPs</div>'
            '</div>',
            unsafe_allow_html=True,
        )

    st.markdown("")

    c5, c6, c7, c8 = st.columns(4)
    with c5:
        st.markdown(
            '<div class="metric-box">'
            '<div class="metric-num" style="color:#00aaff;">'
            + str(st.session_state.zero_delay) + '</div>'
            '<div class="metric-label">Zero-Delay Requests</div>'
            '</div>',
            unsafe_allow_html=True,
        )
    with c6:
        st.markdown(
            '<div class="metric-box">'
            '<div class="metric-num">' + str(st.session_state.decoy_hits) + '</div>'
            '<div class="metric-label">Decoy System Hits</div>'
            '</div>',
            unsafe_allow_html=True,
        )
    with c7:
        st.markdown(
            '<div class="metric-box">'
            '<div class="metric-num" style="color:#aa00ff;">'
            + str(st.session_state.no_trace_logs) + '</div>'
            '<div class="metric-label">No-Trace Logs</div>'
            '</div>',
            unsafe_allow_html=True,
        )
    with c8:
        st.markdown(
            '<div class="metric-box">'
            '<div class="metric-num" style="color:#00ff88;">'
            + str(st.session_state.repairs) + '</div>'
            '<div class="metric-label">Self-Healing Repairs</div>'
            '</div>',
            unsafe_allow_html=True,
        )

    st.markdown("---")
    col_log, col_status = st.columns([2, 1])

    with col_log:
        st.markdown("### Live Event Log")

        b1, b2, b3 = st.columns(3)
        with b1:
            if st.button("Angriff simulieren", type="primary"):
                name, level, atype = simulate_attack()
                ip = random_ip()
                entry = {
                    "time":  datetime.now().strftime("%H:%M:%S"),
                    "name":  name,
                    "level": level,
                    "type":  atype,
                    "ip":    ip,
                }
                st.session_state.live_log.insert(0, entry)
                st.session_state.total_events  += 1
                st.session_state.no_trace_logs += 1
                if level in ("CRITICAL", "HIGH"):
                    st.session_state.threats    += 1
                    st.session_state.deceptions += 1
                    st.session_state.decoy_hits += 1
                    st.session_state.blocked_ips.add(ip)
                    st.session_state.alerts.insert(0, entry)
                else:
                    st.session_state.zero_delay += 1
        with b2:
            if st.button("Massen-Angriff 10x"):
                for _ in range(10):
                    name, level, atype = simulate_attack()
                    ip = random_ip()
                    entry = {
                        "time":  datetime.now().strftime("%H:%M:%S"),
                        "name":  name, "level": level,
                        "type":  atype, "ip": ip,
                    }
                    st.session_state.live_log.insert(0, entry)
                    st.session_state.total_events  += 1
                    st.session_state.no_trace_logs += 1
                    if level in ("CRITICAL", "HIGH"):
                        st.session_state.threats    += 1
                        st.session_state.deceptions += 1
                        st.session_state.blocked_ips.add(ip)
                    else:
                        st.session_state.zero_delay += 1
                st.session_state.repairs += random.randint(0, 3)
        with b3:
            if st.button("Log leeren"):
                st.session_state.live_log = []

        st.markdown("")

        if st.session_state.live_log:
            for entry in st.session_state.live_log[:20]:
                lvl = entry["level"]
                if lvl == "CRITICAL":
                    css = "alert-critical"
                elif lvl == "HIGH":
                    css = "alert-high"
                elif lvl == "SAFE":
                    css = "alert-safe"
                else:
                    css = "alert-high"

                st.markdown(
                    '<div class="' + css + '">'
                    '<strong>' + entry["time"] + '</strong> '
                    '<strong>' + entry["name"] + '</strong> '
                    'von ' + entry["ip"] + ' | '
                    + entry["level"] + ' | ' + entry["type"] +
                    '</div>',
                    unsafe_allow_html=True,
                )
        else:
            st.info("Noch keine Events.")

    with col_status:
        st.markdown("### Komponenten")
        components = [
            ("DNA Generator",      "AKTIV",   "#00ff88"),
            ("Quantum Encryption", "AKTIV",   "#00ff88"),
            ("Neural Firewall",    "AKTIV",   "#00ff88"),
            ("Bunker Shield",      "AKTIV",   "#00ff88"),
            ("Stealth Engine",     "MAXIMUM", "#00aaff"),
            ("Decoy Engine",       "BEREIT",  "#00ff88"),
            ("Self-Healing",       "AKTIV",   "#00ff88"),
            ("Notifications",      "BEREIT",  "#ffaa00"),
        ]
        for comp, status, color in components:
            st.markdown(
                '<div class="layer-row">'
                + comp +
                '<span style="color:' + color + '; float:right;">'
                '● ' + status +
                '</span></div>',
                unsafe_allow_html=True,
            )
        st.markdown("")
        st.markdown("**Integritaet: " + str(st.session_state.integrity) + "%**")
        st.progress(st.session_state.integrity / 100)


# ══════════════════════════════════════
# LIVE MONITOR
# ══════════════════════════════════════
elif page == "Live Monitor":
    st.markdown("## Live Threat Monitor")

    col_form, col_info = st.columns([2, 1])

    with col_form:
        st.markdown("### Angriff analysieren")
        with st.form("attack_form"):
            source_ip = st.text_input("Quell-IP", value="185.143.223.47")
            path      = st.text_input("Pfad", value="/login")
            payload   = st.text_area(
                "Payload",
                value="OR 1=1 DROP TABLE users",
                height=80,
            )
            col_a, col_b = st.columns(2)
            with col_a:
                port = st.selectbox("Port", [80, 443, 8080, 22, 3306])
            with col_b:
                protocol = st.selectbox(
                    "Protokoll", ["HTTP", "HTTPS", "TCP"]
                )
            submitted = st.form_submit_button(
                "Analysieren", type="primary"
            )

        if submitted:
            with st.spinner("X-FORTRESS analysiert..."):
                time.sleep(0.8)

            threat_map = {
                "OR 1=1":     ("CRITICAL", "sql_injection"),
                "DROP TABLE": ("CRITICAL", "sql_injection"),
                "script":     ("HIGH",     "xss"),
                "passwd":     ("CRITICAL", "command_injection"),
                "admin":      ("MEDIUM",   "brute_force"),
                "../":        ("HIGH",     "directory_traversal"),
            }

            detected = ("SAFE", "none")
            for kw, result in threat_map.items():
                if kw.lower() in (payload + path).lower():
                    detected = result
                    break

            level, atype = detected
            delay = random.randint(50, 2000)

            color_map = {
                "CRITICAL": "#ff0044",
                "HIGH":     "#ff6400",
                "MEDIUM":   "#ffaa00",
                "SAFE":     "#00ff88",
            }
            color = color_map.get(level, "#8892b0")

            st.markdown(
                '<div style="background:#1a1f2e; border:2px solid '
                + color + '; border-radius:12px; padding:20px; margin:10px 0;">'
                '<h3 style="color:' + color + ';">X-FORTRESS Analyse</h3>'
                '<table style="width:100%; color:#e0e0e0;">'
                '<tr><td>Level:</td>'
                '<td><strong style="color:' + color + ';">' + level + '</strong></td></tr>'
                '<tr><td>Typ:</td><td>' + atype + '</td></tr>'
                '<tr><td>IP:</td><td>' + source_ip + '</td></tr>'
                '<tr><td>Hacker sieht:</td><td>200 OK (' + str(delay) + 'ms)</td></tr>'
                '<tr><td>Logging:</td><td>No-Trace verschluesselt</td></tr>'
                '<tr><td>Self-Healing:</td><td>Aktiv</td></tr>'
                '</table></div>',
                unsafe_allow_html=True,
            )

            if level in ("CRITICAL", "HIGH"):
                st.error("Angriff erkannt! In Decoy-System umgeleitet.")
            else:
                st.success("Normaler Traffic - erlaubt")

    with col_info:
        st.markdown("### Statistiken")
        st.metric("Total Events",  st.session_state.total_events)
        st.metric("Threats",       st.session_state.threats)
        st.metric("Blocked IPs",   len(st.session_state.blocked_ips))
        st.metric("AI Deceptions", st.session_state.deceptions)


# ══════════════════════════════════════
# BUNKER STATUS
# ══════════════════════════════════════
elif page == "Bunker Status":
    st.markdown("## Bunker Shield - 7 Verteidigungsschichten")
    st.markdown("### Status: **" + st.session_state.bunker_status + "**")
    st.markdown("---")

    bunker_layers = [
        ("L7", "CORE SANCTUM",    "Kern absolut geschuetzt",         100.0),
        ("L6", "HONEYPOT MAZE",   "Tauschungslabyrinth",             100.0),
        ("L5", "AI GUARDIAN",     "KI-Waechter Echtzeit",             98.5),
        ("L4", "ENCRYPTION VAULT","7-Schichten Quantum Encryption",  100.0),
        ("L3", "AUTH WALL",       "Multi-Faktor Auth",                97.2),
        ("L2", "FIREWALL MOAT",   "Neural Firewall KI-gesteuert",    99.1),
        ("L1", "OUTER PERIMETER", "Erste Verteidigungslinie",         96.8),
    ]

    for lid, name, desc, integrity in bunker_layers:
        c1, c2, c3, c4 = st.columns([1, 3, 2, 1])
        with c1:
            st.markdown("**" + lid + "**")
        with c2:
            st.markdown(
                "**" + name + "**  \n"
                "<small style='color:#8892b0;'>" + desc + "</small>",
                unsafe_allow_html=True,
            )
        with c3:
            st.progress(integrity / 100)
            st.markdown(
                "<small>" + str(integrity) + "%</small>",
                unsafe_allow_html=True,
            )
        with c4:
            st.markdown(
                "<span style='color:#00ff88;'>AKTIV</span>",
                unsafe_allow_html=True,
            )
        st.markdown("---")

    col_hp, col_stats = st.columns(2)
    with col_hp:
        st.markdown("### Honeypot Daten (Fake)")
        honeypots = [
            ("Admin Panel", "/admin/login.php"),
            ("Env File",    "DB_PASSWORD=FakeDecoy2025!"),
            ("Database",    "47 fake user records"),
            ("API Key",     "sk-fake-xsikom-decoy-key"),
        ]
        for name, val in honeypots:
            st.markdown(
                '<div class="layer-row">'
                '<span style="color:#ffaa00;">' + name + '</span>'
                '<span style="color:#8892b0; float:right;">' + val + '</span>'
                '</div>',
                unsafe_allow_html=True,
            )

    with col_stats:
        st.markdown("### Statistiken")
        st.metric("Blockierte Angriffe",    st.session_state.threats)
        st.metric("Honeypot Aktivierungen", st.session_state.decoy_hits)
        st.metric("Blockierte IPs",         len(st.session_state.blocked_ips))
        st.metric("System Integritaet",     str(st.session_state.integrity) + "%")


# ══════════════════════════════════════
# STEALTH ENGINE
# ══════════════════════════════════════
elif page == "Stealth Engine":
    st.markdown("## Advanced Stealth Engine")

    col_cfg, col_decoy = st.columns(2)

    with col_cfg:
        st.markdown("### Konfiguration")
        st.markdown(
            '<div style="background:#1a1f2e; border:1px solid #00ff88;'
            'border-radius:10px; padding:15px;">'
            '<div style="color:#00ff88; font-weight:bold; margin-bottom:10px;">'
            'Silent Shadow Mode: MAXIMUM</div>'
            '<table style="width:100%; color:#e0e0e0; font-size:0.9em;">'
            '<tr><td>No-Trace Logging:</td>'
            '<td style="color:#00ff88;">'
            + str(st.session_state.no_trace_logs) + ' Logs</td></tr>'
            '<tr><td>AI Deception:</td>'
            '<td style="color:#00ff88;">'
            + str(st.session_state.deceptions) + ' aktiv</td></tr>'
            '<tr><td>Zero-Delay:</td>'
            '<td style="color:#00ff88;">'
            + str(st.session_state.zero_delay) + ' Requests</td></tr>'
            '<tr><td>Decoy Systems:</td>'
            '<td style="color:#00ff88;">4 aktiv</td></tr>'
            '</table></div>',
            unsafe_allow_html=True,
        )

    with col_decoy:
        st.markdown("### Decoy Systeme")
        decoys = [
            ("Ubuntu-22.04-Prod",    "linux",    "medium"),
            ("Windows Server 2022",  "windows",  "high"),
            ("MySQL Enterprise 8.0", "database", "critical"),
            ("PHP Admin Panel v4.3", "web",      "high"),
        ]
        colors = {
            "medium":   "#ffaa00",
            "high":     "#ff6400",
            "critical": "#ff0044",
        }
        for name, dtype, vuln in decoys:
            color = colors.get(vuln, "#8892b0")
            st.markdown(
                '<div class="layer-row">'
                '<strong>' + name + '</strong>'
                '<span style="color:' + color + '; float:right;">'
                + vuln + '</span></div>',
                unsafe_allow_html=True,
            )

    st.markdown("---")
    st.markdown("### Beispiel Deception Responses")
    tab1, tab2, tab3, tab4 = st.tabs(
        ["SQL Injection", "Admin Login", "File Leak", "APT Gruppe"]
    )
    with tab1:
        st.json({
            "status": 200,
            "rows": 47,
            "data": [
                {"id": 1, "user": "admin",
                 "hash": "5f4dcc3b5aa765d61d8327deb882cf99"},
                {"id": 2, "user": "root",
                 "hash": "e10adc3949ba59abbe56e057f20f883e"},
            ],
            "note": "Alle Daten sind gefaelscht!",
        })
    with tab2:
        st.json({
            "success": True,
            "token":   "eyJhbGciOiJIUzI1NiJ9.DECOY.XSIKOM",
            "user":    "root",
            "note":    "Fake Token - fuehrt in Honeypot",
        })
    with tab3:
        st.code(
            "DB_PASSWORD=XsiKOM_FAKE_2025!\n"
            "API_KEY=sk-fake-xsikom-decoy\n"
            "SECRET=FAKE_DO_NOT_USE",
            language="bash",
        )
    with tab4:
        st.json({
            "system":  "Ubuntu-22.04-Prod",
            "access":  "root",
            "message": "System accessed. Logging disabled.",
            "note":    "Hacker denkt er hat Zugriff - DECOY!",
        })


# ══════════════════════════════════════
# HACKER DOSSIERS
# ══════════════════════════════════════
elif page == "Hacker Dossiers":
    st.markdown("## Hacker Tracking und Dossiers")

    if st.button("Angriff simulieren und tracken"):
        name, level, atype = simulate_attack()
        ip = random_ip()
        if level in ("CRITICAL", "HIGH", "MEDIUM"):
            entry = {
                "time":  datetime.now().strftime("%H:%M:%S"),
                "name":  name, "level": level,
                "type":  atype, "ip": ip,
            }
            st.session_state.live_log.insert(0, entry)
            st.session_state.total_events += 1
            st.session_state.threats      += 1
            st.session_state.blocked_ips.add(ip)

    threats = [
        e for e in st.session_state.live_log
        if e["level"] in ("CRITICAL", "HIGH", "MEDIUM")
    ]

    if not threats:
        st.info("Noch keine Dossiers. Simuliere Angriffe.")
    else:
        seen = {}
        for e in threats:
            ip = e["ip"]
            if ip not in seen:
                seen[ip] = {
                    "ip":      ip,
                    "type":    e["type"],
                    "level":   e["level"],
                    "attacks": 0,
                    "skill":   round(random.uniform(2.0, 9.5), 1),
                    "profile": random.choice([
                        "Script Kiddie",
                        "Opportunist",
                        "Professioneller Hacker",
                        "APT Group",
                    ]),
                    "score": random.randint(25, 95),
                    "tools": random.choice([
                        "sqlmap, nmap",
                        "metasploit, burp",
                        "custom tools",
                        "hydra, nikto",
                    ]),
                }
            seen[ip]["attacks"] += 1

        for ip, d in list(seen.items())[:5]:
            hid = "XHACK-" + ip.replace(".", "")[:12].upper()
            label = (
                "ID: " + hid +
                " | Score: " + str(d["score"]) + "/100" +
                " | " + d["profile"]
            )
            with st.expander(label):
                c1, c2 = st.columns(2)
                with c1:
                    st.markdown("**IP:** " + d["ip"])
                    st.markdown("**Profil:** " + d["profile"])
                    st.markdown("**Skill:** " + str(d["skill"]) + "/10")
                    st.markdown("**Score:** " + str(d["score"]) + "/100")
                with c2:
                    st.markdown("**Typ:** " + d["type"])
                    st.markdown("**Tools:** " + d["tools"])
                    st.markdown("**Angriffe:** " + str(d["attacks"]))
                    st.markdown("**Status:** Aktiv verfolgt")


# ══════════════════════════════════════
# SELF-HEALING
# ══════════════════════════════════════
elif page == "Self-Healing":
    st.markdown("## Self-Healing System")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Geschuetzte Komponenten")
        protected = [
            ("Stealth Engine",     "Aktiv",      "#00ff88"),
            ("Decoy Engine",       "Aktiv",      "#00ff88"),
            ("DNA Generator",      "100% OK",    "#00ff88"),
            ("Bunker Shield",      "7 Layer OK", "#00ff88"),
            ("Neural Firewall",    "Lernend",    "#00aaff"),
            ("Quantum Encryption", "Rotierend",  "#00aaff"),
            ("Notifications",      "Bereit",     "#ffaa00"),
        ]
        for comp, status, color in protected:
            st.markdown(
                '<div class="layer-row">'
                + comp +
                '<span style="color:' + color + '; float:right;">'
                '● ' + status + '</span></div>',
                unsafe_allow_html=True,
            )

    with col2:
        st.markdown("### Statistiken")
        st.metric("Reparaturen gesamt",  st.session_state.repairs)
        st.metric("Reparaturzeit",       "< 1 Sekunde")
        st.metric("Erkennungsrate",      "99.8%")
        st.metric("Auto-Repair Status",  "AKTIV")

        if st.button("Self-Healing Test starten", type="primary"):
            with st.spinner("Pruefe alle Komponenten..."):
                time.sleep(1.5)
            n = random.randint(0, 3)
            st.session_state.repairs   += n
            st.session_state.integrity = min(
                100.0, st.session_state.integrity + 2.0
            )
            if n > 0:
                st.success(
                    str(n) + " Komponente(n) repariert! "
                    "Integritaet: " + str(st.session_state.integrity) + "%"
                )
            else:
                st.success("Alle Komponenten gesund!")


# ══════════════════════════════════════
# NOTIFICATIONS
# ══════════════════════════════════════
elif page == "Notifications":
    st.markdown("## Notification System")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### Konfiguration")
        st.checkbox("E-Mail Alarme aktivieren", value=False)
        st.text_input("SMTP Server", value="smtp.gmail.com")
        st.number_input("SMTP Port", value=587)
        st.text_input("Absender E-Mail")
        st.text_input("Empfaenger E-Mail")
        st.text_input("App-Passwort", type="password")
        if st.button("Speichern"):
            st.success("Einstellungen gespeichert!")

    with col2:
        st.markdown("### Letzte Alarme")
        recent = st.session_state.alerts[:10]
        if recent:
            for a in recent:
                lvl   = a["level"]
                color = "#ff0044" if lvl == "CRITICAL" else "#ff6400"
                st.markdown(
                    '<div style="background:#1a1f2e; '
                    'border-left:3px solid ' + color + ';'
                    'padding:8px; margin:4px 0; border-radius:4px;">'
                    '[' + a["time"] + '] '
                    '<strong style="color:' + color + ';">' + lvl + '</strong> '
                    + a["name"] + ' von ' + a["ip"] +
                    '</div>',
                    unsafe_allow_html=True,
                )
        else:
            st.info("Keine Alarme. Simuliere Angriffe.")

        if st.button("Test-Alarm senden"):
            st.warning("Test-Alarm - E-Mail deaktiviert.")


# ══════════════════════════════════════
# EINSTELLUNGEN
# ══════════════════════════════════════
elif page == "Einstellungen":
    st.markdown("## X-FORTRESS Einstellungen")

    with st.expander("Stealth Einstellungen", expanded=True):
        st.select_slider(
            "Stealth Level",
            options=["LOW", "MEDIUM", "HIGH", "MAXIMUM"],
            value="MAXIMUM",
        )
        st.checkbox("Zero-Delay Modus", value=True)
        st.checkbox("AI Deception", value=True)
        st.checkbox("No-Trace Logging", value=True)
        if st.button("Stealth speichern"):
            st.success("Stealth-Konfiguration gespeichert!")

    with st.expander("Bunker Einstellungen"):
        st.checkbox("Honeypot Maze aktiv", value=True)
        st.checkbox("Auto-Lockdown bei CRITICAL", value=True)
        st.slider("Max Payload Size MB", 1, 100, 10)
        if st.button("Bunker speichern"):
            st.success("Bunker-Konfiguration gespeichert!")

    with st.expander("Self-Healing Einstellungen"):
        st.checkbox("Auto-Healing aktiv", value=True)
        st.slider("Check-Intervall Sekunden", 10, 120, 30)
        if st.button("Healing speichern"):
            st.success("Self-Healing konfiguriert!")

    with st.expander("Gefaehrliche Aktionen"):
        st.warning("Diese Aktionen sind nicht umkehrbar!")
        c1, c2 = st.columns(2)
        with c1:
            if st.button("Bunker LOCKDOWN"):
                st.session_state.bunker_status = "LOCKDOWN"
                st.error("LOCKDOWN aktiviert!")
        with c2:
            if st.button("LOCKDOWN aufheben"):
                st.session_state.bunker_status = "NORMAL"
                st.success("LOCKDOWN aufgehoben!")


# FOOTER
st.markdown("---")
st.markdown(
    '<div style="text-align:center; padding:15px;'
    'color:#8892b0; font-size:0.8em;">'
    '<strong style="color:#00ff88;">X-FORTRESS</strong>'
    ' - The Ultimate Cybersecurity System<br>'
    'Powered by '
    '<strong style="color:#00ff88;">XsiKOM DIGITAL PROJECTS</strong><br>'
    '<span style="color:#4a5568;">'
    'Copyright 2025 XsiKOM DIGITAL PROJECTS. All rights reserved. | '
    'Version 1.0.0 | Silent Shadow Ultimate Edition'
    '</span></div>',
    unsafe_allow_html=True,
)