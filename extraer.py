from pathlib import Path
import re
import time
import pandas as pd
import requests
from bs4 import BeautifulSoup

DATA = Path(__file__).resolve().parent / "data"
BASE = "https://www.transfermarkt.com"
LIGA = BASE + "/laliga/startseite/wettbewerb/ES1/saison_id/2026"
TABLA = LIGA.replace("startseite", "tabelle")

def filas(url):
    respuesta = requests.get(url, timeout=35)
    respuesta.raise_for_status()
    pagina = BeautifulSoup(respuesta.content, "html.parser")
    tabla = pagina.select_one("table.items")
    if tabla is None:
        raise ValueError(f"No aparece la tabla esperada en {url}")
    return [fila.find_all("td", recursive=False) for fila in tabla.select("tbody > tr") if fila.parent.parent == tabla]

def extraer():
    clubes, jugadores, clasificacion = [], [], []
    for c in filas(LIGA):
        enlace = c[0].a
        slug, club = re.search(r"/([^/]+)/startseite/verein/(\d+)", enlace["href"]).groups()
        url = f"{BASE}/{slug}/leistungsdaten/verein/{club}/plus/1?reldata=ES1%262026"
        clubes.append(dict(id_club=club, Equipo=enlace["title"], fuente=url))
        for j in filas(url):
            ficha = j[1].select_one('a[href*="/profil/spieler/"]')
            if ficha is None:
                continue
            valor = lambda i: j[i].get_text(strip=True)
            jugadores.append(dict(id_club=club,id_jugador=ficha["href"].split("/")[-1],Jugador=ficha["title"],Pos=j[1].select("tr")[-1].get_text(strip=True),Edad=valor(2),PJ=valor(5),Gls=valor(6),Ast=valor(7),Min=valor(14)))
        time.sleep(1)
    for c in filas(TABLA):
        club = re.search(r"/verein/(\d+)",c[1].a["href"])[1]
        gf,gc = c[7].get_text(strip=True).split(":")
        clasificacion.append(dict(id_club=club,MP=c[3].get_text(strip=True),GF=gf,GC=gc))
    assert len(clubes)==len(clasificacion)==20 and len({j["id_club"] for j in jugadores})==20
    DATA.mkdir(exist_ok=True)
    pd.DataFrame(clubes).to_excel(DATA / "clubes.xlsx", index=False)
    pd.DataFrame(jugadores).to_csv(DATA / "jugadores.csv", index=False)
    pd.DataFrame(clasificacion).to_parquet(DATA / "clasificacion.parquet", index=False)
    pd.Series([pd.Timestamp.now(tz="Europe/Madrid").isoformat()]).to_csv(DATA/"consulta.txt",index=False,header=False)

if __name__ == "__main__":
    extraer()
    url = "https://www.football-data.co.uk/mmz4281/2627/SP1.csv"
    columnas = ["Date", "HomeTeam", "AwayTeam", "FTHG", "FTAG", "HxG", "AxG", "HS", "AS"]
    pd.read_csv(url, usecols=columnas).to_csv(DATA / "partidos.csv", index=False)


