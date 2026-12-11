import os
print("==================================================")
print("  Nasa Snatcher - ERROR AND STATUS PANEL")
print("  (Please keep this window open. Any error")
print("   or status changeis being showed here.)")
print("==================================================")
import threading
import requests
import tkinter as tk
import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt

root = tk.Tk()
root.title("Nasa-Snatcher v0.1")

ana_liste = ""      # Planets, moons, spacecraft
kaya_liste = ""     # 1.6M asteroids (loaded from disk or downloaded)
tumu_mod = False    # False = Hızlı Mod, True = Tümü (Asteroitler dahil)

texter = tk.Text()
texter.grid(row=0, column=0)
texter.insert(tk.END, "NASA data downloading, Pleasse wait...")

def baslangic_yukle():
    global ana_liste, kaya_liste, tumu_mod
    mb = requests.get("https://ssd.jpl." + "nasa.gov/api/horizons.api?format=text&COMMAND='MB'").text
    sb = requests.get("https://ssd.jpl." + "nasa.gov/api/horizons.api?format=text&COMMAND='SB'").text
    ana_liste = mb + "\n" + sb

    # If we already saved rocks on PC before, load them from disk in 0.5 sec!
    if os.path.exists("kayalar.txt"):
        kaya_liste = open("kayalar.txt", encoding="utf-8").read()
        tumu_mod = True
        msg = "Ready! Planets + Saved Asteroids loaded from disk! Press Enter in the search box to view"
    else:
        msg = "Ready! (Fast Mode: Planets/moons only. For asteroids, press 'Download Rock List'. Press Enter in the search box to view"

    root.after(0, lambda: (
        mod_btn.config(text="Mod: All" if tumu_mod else "Mod: Fast"),
        texter.delete("1.0", tk.END),
        texter.insert(tk.END, msg)
    ))

threading.Thread(target=baslangic_yukle, daemon=True).start()

# --- Search Bar & New Mode/Update Buttons ---
arama_frame = tk.Frame(root)
arama_frame.grid(row=0, column=1)

tk.Label(arama_frame, text="Search (Name/ID):").pack()
ara_entry = tk.Entry(arama_frame)
ara_entry.pack(pady=5)

def filtrele(event=None):
    aranan = ara_entry.get().lower().strip()
    texter.delete("1.0", tk.END)
    kaynak = (ana_liste + "\n" + kaya_liste) if tumu_mod else ana_liste
    
    # If box is empty (or you hit Enter on empty), show the first 100 lines!
    if not aranan:
        texter.insert(tk.END, "\n".join(kaynak.splitlines()[:100]))
        return
        
    # Even 1 letter (like "a") will now search and show the top 100 matches!
    bulunan = [satir for satir in kaynak.splitlines() if aranan in satir.lower()]
    texter.insert(tk.END, "\n".join(bulunan[:100]))

ara_entry.bind("<KeyRelease>", filtrele)

def mod_degistir():
    global tumu_mod
    if not tumu_mod and not kaya_liste:
        texter.delete("1.0", tk.END)
        texter.insert(tk.END, "Click 'Update/dowload List' first!")
        return
    tumu_mod = not tumu_mod
    mod_btn.config(text="Mode: Tümü" if tumu_mod else "Mode: Hızlı")
    filtrele()  # Refresh search immediately!

mod_btn = tk.Button(arama_frame, text="Mod: Hızlı", command=mod_degistir, width=22)
mod_btn.pack(pady=3)

def kaya_guncelle():
    guncelle_btn.config(state="disabled", text="Downloading... Please wait...")
    def indir_is():
        global kaya_liste, tumu_mod
        u = "https://ssd-api.jpl." + "nasa.gov/sbdb_query.api"
        data = requests.get(u, params={"fields": "spkid,full_name", "sb-kind": "a"}).json()["data"]
        kaya_liste = "\n".join([f"  {row[0]}  {row[1].strip()}" for row in data])
        open("kayalar.txt", "w", encoding="utf-8").write(kaya_liste)
        tumu_mod = True
        root.after(0, lambda: (
    mod_btn.config(text="Mode: All" if tumu_mod else "Mode: Fast"),
    filtrele()
))

    threading.Thread(target=indir_is, daemon=True).start()
    
guncelle_btn = tk.Button(arama_frame, text="'Update/dowload List'", command=kaya_guncelle, width=22)
guncelle_btn.pack(pady=3)

ara_entry.bind("<KeyRelease>", filtrele)

u1 = tk.Label(text="Ephem Type? -default Vektor")
u1.grid(row=1, column=0)
ep=tk.Listbox(exportselection=False)
items = ["Vectors","Kepler","Observer","Approach","None"]
for item in items:
    ep.insert(tk.END, item)
ep.grid(row=1, column=1)
ephem= None
ephemr = "VECTORS" 
make_ephem = "YES"

def secim_al(event):
    global ephem, ephemr, make_ephem
    if ep.curselection():
        ephem = ep.get(ep.curselection()[0])
        
        if ephem == "Vectors":
            ephemr = "VECTORS"
            make_ephem = "YES"
        elif ephem == "Kepler":
            ephemr = "ELEMENTS"
            make_ephem = "YES"
        elif ephem == "Observer":
            ephemr = "OBSERVER"
            make_ephem = "YES"
        elif ephem == "Approach":
            ephemr = "APPROACH"
            make_ephem = "YES"
        elif ephem == "None":
            make_ephem = "NO"  # Turns off ephemeris generation

            
ep.bind("<<ListboxSelect>>", secim_al)
u2 =tk.Label(text = "ID (Target)")
u2.grid(row=2,column=0)
Komutw = tk.Entry()
Komutw.grid(row=2,column=1)
u3 =tk.Label(text = "Center. Format: 500@ID ")
u3.grid(row=3,column=0)
Merkez = tk.Entry()
Merkez.grid(row=3,column=1)

#--------------------------------------------------------------------
start_var = tk.StringVar(value="2026-12-10")
stop_var = tk.StringVar(value="2026-12-15")
step_var = tk.StringVar(value="1d")


# 2. Frame on your grid
zaman_frame = tk.Frame(root)
zaman_frame.grid(row=4, column=0, columnspan=2)

# 3. Link each Entry to its variable using textvariable=
tk.Label(zaman_frame, text="Start Date. Format: 2026-12-10").pack(side="left")
tk.Entry(zaman_frame, textvariable=start_var, width=10).pack(side="left", padx=5)

tk.Label(zaman_frame, text="End Date. Format: 2026-12-10").pack(side="left")
tk.Entry(zaman_frame, textvariable=stop_var, width=10).pack(side="left", padx=5)

tk.Label(zaman_frame, text="Step size Format: 1d ,15m,2y").pack(side="left")
tk.Entry(zaman_frame, textvariable=step_var, width=5).pack(side="left", padx=5)

#--------------------------------------------------------------------


url = 'https://ssd.jpl.nasa.gov/api/horizons.api'
Show = tk.Text()
Show.grid(row=6, column=0)

def nasa_get():  
    komut = Komutw.get().strip()
    mkr =Merkez.get()
    start = start_var.get()
    stop=stop_var.get()
    step=step_var.get()
    if not mkr:
        Show.delete("1.0", tk.END)
        Show.insert(tk.END, "Type an Center ID first! ")
        return
    if not komut:
        Show.delete("1.0", tk.END)
        Show.insert(tk.END, "Type an Target ID first! ")
        return
    if komut.isdigit() and len(komut) >= 7:
        cmd = f"'DES={komut};'"
    else:
     cmd = f"'{komut}'"
    params = {'format': 'json', 
              'COMMAND':  cmd, 
              'MAKE_EPHEM': f"'{make_ephem}'",
              'EPHEM_TYPE': ephemr, 
              'CENTER': f"'{mkr}'",
              'START_TIME': f"'{start}'",
              'STOP_TIME':  f"'{stop}'",
              'STEP_SIZE':  f"'{step}'",
              'CSV_FORMAT': 'YES'}
    res = requests.get(url, params=params).json()
    print(res['result'])
    output = res.get('result', res.get('error', 'Hata'))
    Show.delete("1.0", tk.END)  # Clears old output before inserting new data
    Show.insert(tk.END, output)
Btn = tk.Button(text="Get... ", command=nasa_get)  # No quotes around nasa_get, defined AFTER def nasa_get()
Btn.grid(row=5, column=0)

def ciz_3d(raw_text, isim, merkez):
    if "$$SOE" not in raw_text:
        return
    veri_blok = raw_text.split("$$SOE")[1].split("$$EOE")[0].strip()

    xs, ys, zs, tarihler, mesafeler = [], [], [], [], []
    for satir in veri_blok.splitlines():
        parcalar = satir.split(",")
        tarihler.append(parcalar[1].strip())       # Calendar Date!
        xs.append(float(parcalar[2]))              # X (km)
        ys.append(float(parcalar[3]))              # Y (km)
        zs.append(float(parcalar[4]))              # Z (km)
        mesafeler.append(float(parcalar[9]))       # RG = Distance from center (km)!

    fig = plt.figure(figsize=(7, 7), facecolor="#0b0d17")
    ax = fig.add_subplot(111, projection="3d", facecolor="#0b0d17")

    ax.xaxis.set_pane_color((0.05, 0.06, 0.1, 1.0))
    ax.yaxis.set_pane_color((0.05, 0.06, 0.1, 1.0))
    ax.zaxis.set_pane_color((0.05, 0.06, 0.1, 1.0))
    ax.tick_params(colors="gray")

    merkez_id = merkez.split("@")[-1]

    ax.scatter(0, 0, 0, color="#ffcc00", s=120, label=f"Center ({merkez_id})")
    # picker=5 lets you click within 5 pixels of the line!
    ax.plot(xs, ys, zs, color="#00e5ff", linewidth=1.5, picker=5, label=f"Target ({isim})")
    ax.scatter(xs[0], ys[0], zs[0], color="#00ff88", s=60, label="Starting Pozition")
    ax.scatter(xs[-1], ys[-1], zs[-1], color="#ff3b5c", s=60, label="End Pozition")

    # White dot that jumps to wherever you click!
    secili_nokta, = ax.plot([], [], [], "wo", markersize=8)

    def tiklandi(event):
        if len(event.ind) > 0:
            i = event.ind[0]  # Index of the point you clicked!
            secili_nokta.set_data([xs[i]], [ys[i]])
            secili_nokta.set_3d_properties([zs[i]])
            ax.set_title(f"{tarihler[i]}  |  Distance: {mesafeler[i]:,.0f} km", color="#00ff88", pad=15)
            fig.canvas.draw_idle()

    fig.canvas.mpl_connect("pick_event", tiklandi)

    ax.set_xlabel("X (km)", color="white")
    ax.set_ylabel("Y (km)", color="white")
    ax.set_zlabel("Z (km)", color="white")
    ax.set_title(f"Target: {isim}  |  Center: {merkez_id} (Click to the orbit for details)", color="white", pad=15)
    
    leg = ax.legend(facecolor="#161b2e", edgecolor="gray")
    for t in leg.get_texts():
        t.set_color("white")

    plt.show()

def ciz_tikla():
    isim = Komutw.get().strip()
    merkez = Merkez.get().strip()
    raw_text = Show.get("1.0", tk.END)
    ciz_3d(raw_text, isim, merkez)
yrg = tk.Button(text="Draw- Only Vectors!", command=ciz_tikla)  # No quotes around nasa_get, defined AFTER def nasa_get()
yrg.grid(row=5, column=2)

root.mainloop()