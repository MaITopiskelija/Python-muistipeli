"""
Muistipelin pääohjelma

"""

import os
import random
import tkinter
import time
from PIL import ImageTk
from tkinter import messagebox
from intro import valitse_taso, valitse_tila

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Globaalit muuttujat määritellään main() funktiossa
RIVIEN_MAARA = 0
SARAKKEIDEN_MAARA = 0
KUVIEN_POLKU = ""


def main():
    # Pelin pääfunktio. Asetukset ja pelin aloitus.
    global RIVIEN_MAARA, SARAKKEIDEN_MAARA, KUVIEN_POLKU
    
    # Valitse pelitila ja vaikeustaso
    tila = valitse_tila()
    if not tila:
        exit()
        
    taso = valitse_taso()
    if not taso:
        exit()
    
    RIVIEN_MAARA = taso[0]    # rivien määrä
    SARAKKEIDEN_MAARA = taso[1]    # sarakkeiden määrä
    KUVIEN_POLKU = tila[1]

    if (RIVIEN_MAARA * SARAKKEIDEN_MAARA) % 2 != 0:
        raise ValueError("Pelilaudan korttien määrä (rivit x sarakkeet) pitää olla parillinen!")

    # Luo peli-ikkuna
    juuri = tkinter.Tk()
    juuri.title("Muistipeli")
    juuri.geometry("+300+200")
    juuri.resizable(0, 0)
    juuri.bind("<Escape>", lambda tapahtuma: exit())
    juuri.bind("<Return>", lambda tapahtuma: uudelleenkaynnitys(juuri))

    piirra_pelilauta(juuri)

    juuri.mainloop()


def uudelleenkaynnitys(juuri):
    # Käynnistää pelin uudelleen
    juuri.destroy()
    main()


def piirra_pelilauta(juuri):
    # Piirtää pelilaudan ruudulle
    aloitusaika = time.time()
    vastaukset, kuvien_valimuisti = tee_vastaukset(juuri)
    juuri.kuvien_valimuisti = kuvien_valimuisti

    oletuskuvan_polku = os.path.join(BASE_DIR, "images", "pic0.png")
    oletuskuva = ImageTk.PhotoImage(master=juuri, file=oletuskuvan_polku)
    juuri.oletuskuva = oletuskuva

    napit = []
    for rivi in range(RIVIEN_MAARA):
        for sarake in range(SARAKKEIDEN_MAARA):
            nappi = tkinter.Button(juuri, image=oletuskuva)
            napit.append(nappi)
            nappi.grid(column=sarake, row=rivi)

    napit = jarjesta_laudalle(napit)

    for rivi in range(RIVIEN_MAARA):
        for sarake in range(SARAKKEIDEN_MAARA):
            napit[rivi][sarake].config(
                command=lambda r=rivi, s=sarake:
                vaihda_kuva(napit, r, s, vastaukset, juuri, oletuskuva, aloitusaika)
            )

    return napit


def jarjesta_laudalle(lista):
    # Järjestää napit listaksi
    jarjestetty_lista = []
    for i in range(0, len(lista), SARAKKEIDEN_MAARA):
        jarjestetty_lista.append(lista[i:i + SARAKKEIDEN_MAARA])
    return jarjestetty_lista


def tee_vastaukset(juuri):
    # Luo satunnaiset vastaukset pelilaudalle
    kuvien_valimuisti = {}
    kaikki_tiedostot = [f for f in os.listdir(os.path.join(BASE_DIR, "images")) 
                       if f.endswith(".png") and f != "pic0.png"]

    if len(kaikki_tiedostot) < (RIVIEN_MAARA * SARAKKEIDEN_MAARA) // 2:
        raise ValueError("Ei ole riittävästi kortteja pelilaudalle!")

    valitut_tiedostot = random.sample(kaikki_tiedostot, (RIVIEN_MAARA * SARAKKEIDEN_MAARA) // 2)
    vastaukset = []
    
    for tiedostonimi in valitut_tiedostot:
        polku = os.path.join(BASE_DIR, "images", tiedostonimi)
        kuva = ImageTk.PhotoImage(master=juuri, file=polku)
        kuvien_valimuisti[tiedostonimi] = kuva
        vastaukset.append(kuva)
        vastaukset.append(kuva)  # Lisää sama kuva kahdesti (pari)
    
    random.shuffle(vastaukset)  # Sekoitaa kuvat
    vastaukset = jarjesta_laudalle(vastaukset)
    return vastaukset, kuvien_valimuisti


def vaihda_kuva(napit, rivi, sarake, vastaukset, juuri, oletuskuva, aloitusaika):
    
    napit[rivi][sarake].config(image=vastaukset[rivi][sarake], bg="gray50")
    
    if not onko_ensimmainen(napit):
        x, y = etsi_ensimmainen(napit, rivi, sarake)
        if x is None or y is None:
            return
            
        # Tarkistaa parit
        if vastaukset[rivi][sarake] == vastaukset[x][y]:
            # Parit löytyivät!
            napit[rivi][sarake].config(state=tkinter.DISABLED, bg="white")
            napit[x][y].config(state=tkinter.DISABLED, bg="white")
            
            # Tarkistaa onko peli loppu
            if onko_peli_ohi(napit):
                kulunut_aika = int(time.time() - aloitusaika)
                messagebox.showinfo(title="Onnistuit!", 
                                  message=f"Aikasi {kulunut_aika} sekuntia!")
                napit[rivi][sarake].after(1000, lambda: uudelleenkaynnitys(juuri))
        else:
            # Jos parit ei samat, piilottaa napit
            napit[rivi][sarake].after(800, piilota_napit, napit, rivi, sarake, x, y, oletuskuva)


def onko_ensimmainen(napit):
    # Tarkistaa onko tämä ensimmäinen käännetty kortti
    laskuri = 0
    for rivi in range(RIVIEN_MAARA):
        for sarake in range(SARAKKEIDEN_MAARA):
            if napit[rivi][sarake]["bg"] == "gray50":
                laskuri += 1
    return laskuri % 2 == 1


def etsi_ensimmainen(napit, rivi, sarake):
    # Etsii ensimmäisen käännetyn kortin sijainnin
    for i in range(RIVIEN_MAARA):
        for j in range(SARAKKEIDEN_MAARA):
            if napit[i][j]["bg"] == "gray50" and (i != rivi or j != sarake):
                return i, j
    return None, None


def piilota_napit(napit, rivi, sarake, x, y, oletuskuva):
    # Piilottaa napit hetken päästä
    if x is None or y is None:
        return
    napit[rivi][sarake].config(image=oletuskuva, bg="white")
    napit[x][y].config(image=oletuskuva, bg="white")


def onko_peli_ohi(napit):
    # Tarkistaa löytyikö kaikki parit
    for rivi in range(RIVIEN_MAARA):
        for sarake in range(SARAKKEIDEN_MAARA):
            if napit[rivi][sarake]["state"] != tkinter.DISABLED:
                return False
    return True


if __name__ == "__main__":
    main()