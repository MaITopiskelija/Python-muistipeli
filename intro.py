"""
Tiedosto: intro.py
Muistipelin alkuvalikot
"""

import tkinter as tk


def klikattu(ensimmainen_arvo, toinen_arvo, ikkuna, tieto_lista):
    # Tallentaa valitut arvot ja sulkee ikkunan
    tieto_lista.append(ensimmainen_arvo)
    tieto_lista.append(toinen_arvo)
    ikkuna.destroy()


def valitse_tila():
    # Valitsee pelitilan
    valittu_tila = []
    alkuikkuna = tk.Tk()
    alkuikkuna.title("Säännöt ja pelitila")
    alkuikkuna.geometry("+200+100")
    alkuikkuna.resizable(0, 0)
    alkuikkuna.bind("<Escape>", lambda tapahtuma: exit())
    
    saannot = tk.Label(alkuikkuna, text="\n1. Käännä esiin mitkä tahansa kaksi korttia.\n"
                                      "2. Jos kortit ovat samat, ne jäävät näkyviin.\n"
                                      "3. Muussa tapauksessa ne käännetään takaisin piiloon.\n"
                                      "4. Peli päättyy, kun kaikki parit on löydetty.\n"
                                      "5. Uusi peli käynnistyy automaattisesti.\n"
                                      "6. Paina ENTER vaihtaaksesi pelitilaa.\n"
                                      "7. Paina ESC poistuaksesi.\n",
                       width=48,
                       bg="misty rose")
    saannot.pack(side=tk.TOP)

    varillinen_tila = tk.Button(alkuikkuna, text="ALOITA PELI", width=23, height=5, bg="rosy brown",
                               command=lambda: klikattu(1, 'images/', alkuikkuna, valittu_tila))
    varillinen_tila.pack(side=tk.LEFT)

    alkuikkuna.mainloop()
    return valittu_tila


def valitse_taso():
    # Valitsee vaikeustason
    valittu_taso = []
    tasoikkuna = tk.Tk()
    tasoikkuna.title("Valitse vaikeustaso")
    tasoikkuna.geometry("+200+100")
    tasoikkuna.resizable(0, 0)
    tasoikkuna.bind("<Escape>", lambda tapahtuma: exit())

    helppo = tk.Button(tasoikkuna, text="HELPPO\n3x4", width=15, height=5, bg="alice blue",
                      command=lambda: klikattu(3, 4, tasoikkuna, valittu_taso))
    helppo.pack(side=tk.LEFT)

    keskitaso = tk.Button(tasoikkuna, text="KESKITASO\n4x6", width=15, height=5, bg="lavender blush",
                         command=lambda: klikattu(4, 6, tasoikkuna, valittu_taso))
    keskitaso.pack(side=tk.LEFT)

    vaikea = tk.Button(tasoikkuna, text="VAIKEA\n5x8", width=15, height=5, bg="lavender",
                      command=lambda: klikattu(5, 8, tasoikkuna, valittu_taso))
    vaikea.pack(side=tk.LEFT)

    tasoikkuna.mainloop()
    return valittu_taso