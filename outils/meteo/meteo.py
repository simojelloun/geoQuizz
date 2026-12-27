"""Météo réelle des 80 aéroports du Tour du monde, prévisions NOAA GFS (domaine public), pas de 3 h.
Écrit meteo.json : t = heure du premier pas (ms), h = heures par pas, a = par pays, r = nuages le long de chaque trajet (0 à 9)."""
import sys, os, json, math, datetime as dt, urllib.request as ur, tempfile
from concurrent.futures import ThreadPoolExecutor
import rasterio

BASE = "https://noaa-gfs-bdp-pds.s3.amazonaws.com/"
CHAMPS = {"vis": ":VIS:surface:", "neige": ":SNOD:surface:", "temp": ":TMP:2 m above ground:", "u": ":UGRD:10 m above ground:",
          "v": ":VGRD:10 m above ground:", "pluie": ":PRATE:surface:", "flocons": ":CSNOW:surface:", "cape": ":CAPE:surface:",
          "bas": ":LCDC:low cloud layer:", "nuages": ":TCDC:entire atmosphere:"}
PAS, HEURES = 3, 36


def lire(url, debut=None, fin=None):
    q = ur.Request(url, headers={"User-Agent": "Python-urllib"})
    if debut is not None:
        q.add_header("Range", f"bytes={debut}-{fin}")
    for essai in range(4):
        try:
            return ur.urlopen(q, timeout=40).read()
        except OSError:
            if essai == 3:
                raise


def fichier(run, f):
    return f"{BASE}gfs.{run:%Y%m%d}/{run:%H}/atmos/gfs.t{run:%H}z.pgrb2.0p25.f{f:03d}"


def dernier(now):
    """Dernier calcul dont toutes les échéances utiles sont déjà en ligne."""
    run = now.replace(hour=now.hour // 6 * 6, minute=0, second=0, microsecond=0)
    for _ in range(6):
        f0 = int((now - run).total_seconds() // 3600) // PAS * PAS
        try:
            ur.urlopen(ur.Request(fichier(run, f0 + HEURES) + ".idx", method="HEAD"), timeout=20)
            return run, f0
        except OSError:
            run -= dt.timedelta(hours=6)
    raise SystemExit("aucun calcul GFS disponible")


def champ(arg):
    run, f, nom, points = arg
    L = IDX[f]
    i = next(i for i, l in enumerate(L) if CHAMPS[nom] in l and " ave " not in l)
    d, e = int(L[i].split(":")[1]), int(L[i + 1].split(":")[1]) - 1
    with tempfile.NamedTemporaryFile(suffix=".grib2") as t:
        t.write(lire(fichier(run, f), d, e)); t.flush()
        with rasterio.open(t.name) as s:
            z = s.read(1); inv = ~s.transform
            out = []
            for la, lo in points:
                for k in (lo, lo + 360):
                    x, y = inv * (k, la)
                    if 0 <= x <= s.width:
                        break
                out.append(float(z[min(s.height - 1, int(y)), min(s.width - 1, int(x))]))
            return (f, nom), out


def trajet(p, q, n=7):
    dl = (q[1] - p[1] + 540) % 360 - 180
    return [(p[0] + (q[0] - p[0]) * k / (n + 1), (p[1] + dl * k / (n + 1) + 540) % 360 - 180) for k in range(1, n + 1)]


if __name__ == "__main__":
    ici = os.path.dirname(os.path.abspath(__file__)); V = json.load(open(ici + "/lieux.json"))["villes"]; C = list(V)
    run, f0 = dernier(dt.datetime.now(dt.timezone.utc)); F = list(range(f0, f0 + HEURES + 1, PAS))
    pts = [tuple(V[c]) for c in C]; R = [(C[i - 1], C[i]) for i in range(1, len(C))]
    for a, b in R:
        pts += trajet(V[a], V[b])
    with ThreadPoolExecutor(8) as ex:
        IDX = dict(zip(F, ex.map(lambda f: lire(fichier(run, f) + ".idx").decode().splitlines(), F)))
        D = dict(ex.map(champ, [(run, f, n, pts) for f in F for n in CHAMPS]))
    g = lambda n, i, k=1: [round(D[f, n][i] * k) for f in F]
    a = {c: {"c": g("nuages", i), "b": g("bas", i), "p": g("pluie", i, 36000), "s": g("flocons", i), "v": [min(99, round(D[f, "vis"][i] / 100) / 10) for f in F],
             "u": g("u", i), "w": g("v", i), "T": g("temp", i), "o": g("cape", i), "n": [0 if x > 5000 else x for x in g("neige", i, 100)]} for i, c in enumerate(C)}
    r = {p + q: ["".join(str(min(9, int(D[f, "nuages"][len(C) + 7 * j + k] / 10.01))) for k in range(7)) for f in F] for j, (p, q) in enumerate(R)}
    t = int((run + dt.timedelta(hours=f0)).timestamp() * 1000)
    json.dump({"t": t, "h": PAS, "a": a, "r": r}, open(sys.argv[1] if len(sys.argv) > 1 else "meteo.json", "w"), separators=(",", ":"))
    print(run, F, len(C), "pays")
