import numpy as np
import pygame

EN, BOY = 720, 900
TAM_TUR = 2* np.pi
rastgele = np.random.default_rng(7)
MOR = np.array ([150, 70, 255])
MAVI =np.array ([20,130,255])
PEMBE =np.array ([255,90,190])
TURKUAZ =np.array ([60,240,220])
TURUNCU =np.array ([255,150,80])

def ciz (tuval , x, y, z, renk, guc):
    egim = 0.25
    y2 = y * np.cos(egim) - z * np.sin(egim)
    z2 = y * np.sin(egim) + z * np.cos(egim)
    buyutme = 1150/ (6 - z2)
    px = (EN / 2 + x * buyutme).astype(int)
    py = (BOY * 0.60 - y2 * buyutme).astype(int)
    icerde = (px >= 0) & (px < EN) & (py >= 0) & (py < BOY)
    isik = renk * np.reshape(guc, (-1, 1))
    np.add.at(tuval, (px[icerde], py[icerde]), isik[icerde])

def deniz_yap(tuval):
    derinlik = np.linspace(1, 0, BOY).reshape(1, BOY, 1)
    tuval += np.array([2, 11, 24]) * derinlik ** 1.5
    n = 40000
    x = rastgele.uniform(-3.5, 3.5, n)
    z = rastgele.uniform(-2.5, 1.8, n)
    y = -1.4 + 0.06 * np.sin(x * 3) * np.cos(z * 4)
    renk = np.tile([40, 90, 150], (n, 1))
    ciz(tuval, x, y, z, renk, rastgele.uniform(0.05, 0.4, n))

def karistir(renk1, renk2, oran):
    oran = np.clip(oran, 0, 1).reshape(-1, 1)
    return renk1 * (1 - oran) + renk2 * oran

def yer(zaman):
    x = 0.95 * np.sin(zaman * 0.45)
    y = 0.75 + 0.25 * np.sin(zaman * 0.8)
    z = 0.5 * np.cos(zaman * 0.45)
    return x, y, z
N = 16000
S_U = rastgele.random(N) ** 0.7
S_ACI = rastgele.uniform(0, TAM_TUR, N)
S_GUC = 0.10 + 0.35 * np.abs(np.cos(S_ACI * 6)) ** 12 + 0.45 * S_U ** 14
S_RENK = karistir(PEMBE, MOR, S_U * 1.6)
S_RENK = karistir(S_RENK, TURKUAZ, S_U * 3 - 2)


def sapka_ciz(tuval, t):
    nabiz = np.sin(t * 2.6)
    mx, my, mz = yer(t)
    r = 0.62 * np.sin(S_U * 1.75) * (1 - 0.20 * nabiz * S_U)
    x = mx + r * np.cos(S_ACI)
    y = my + 0.50 * np.cos(S_U * 1.75) * (1 + 0.15 * nabiz)
    z = mz + r * np.sin(S_ACI)
    ciz(tuval, x, y, z, S_RENK, S_GUC)
K = 24000
K_S = rastgele.random(K)
K_NO = rastgele.integers(0, 22, K)
K_KALIN = K_NO < 6
K_ACI = K_NO * TAM_TUR / np.where(K_KALIN, 6, 16)
K_R = np.where(K_KALIN, 0.16, 0.54)
K_BOY = np.where(K_KALIN, 1.0, 1.7)
K_EN = np.where(K_KALIN, 0.05, 0.006)
K_X = rastgele.normal(0, 1, K) * K_EN
K_Z = rastgele.normal(0, 1, K) * K_EN
K_RENK = karistir(PEMBE, MAVI, K_S * 1.2)


def kol_ciz(tuval, t):
    nabiz = np.sin(t * 2.6 - K_S * 3)
    mx, my, mz = yer(t - K_S * 0.9)
    r = K_R * (1 - 0.20 * nabiz) * (1 - 0.4 * K_S)
    dalga = 0.13 * K_S * np.sin(t * 2 - K_S * 7 + K_NO)
    x = mx + r * np.cos(K_ACI) + dalga + K_X
    y = my - K_S * K_BOY
    z = mz + r * np.sin(K_ACI) + dalga + K_Z
    ciz(tuval, x, y, z, K_RENK, 0.38 * (1 - K_S) ** 0.7)

def uyandir( uyanma,bx,t):
    mx, my, mz = yer(t)
    yakin = np.exp(-((mx - bx) / 0.38) ** 2)
    return max(uyanma * 0.992, uyanma + (yakin - uyanma) * 0.09)

def dal_yap(x, y, aci, boy, noktalar):
     if boy < 0.07:
        return
     s = np.linspace(0, 1, int(boy * 420))
     x2 = x + boy * np.sin(aci)
     y2 = y + boy * np.cos(aci)
     dal = np.stack([x + s * (x2 - x), y + s * (y2 - y)], axis=1)
     noktalar.append(dal)
     for donus in (-0.45, 0.4):
        yeni_aci = aci + donus + rastgele.normal(0, 0.12)
        dal_yap(x2, y2, yeni_aci, boy * 0.74, noktalar) 

MERCANLAR = []
for i in range(9):
    noktalar = []
    dal_yap(0, 0, 0, rastgele.uniform(0.20, 0.30), noktalar)
    nokta = np.concatenate(noktalar)
    renk = karistir(MOR, [PEMBE, TURUNCU, TURKUAZ][i % 3], nokta[:, 1] * 1.3)
    MERCANLAR.append({
        "bx": -1.95 + i * 0.49,
        "bz": rastgele.uniform(-1.3, 0.6),
        "x": nokta[:, 0],
        "y": nokta[:, 1],
        "z": rastgele.normal(0, 0.05, len(nokta)),
        "renk": renk,
        "uyanma": 0,
    })       

def mercan_ciz(tuval, t):
    for m in MERCANLAR:
        m["uyanma"] = uyandir(m["uyanma"], m["bx"], t)
        boy = 0.75 + 0.25 * m["uyanma"]
        sallan = 0.05 * m["y"] * np.sin(t * 1.3 + m["bx"] * 4)
        x = m["bx"] + m["x"] * boy + sallan
        y = m["y"] * boy - 1.4
        z = m["bz"] + m["z"]
        ciz(tuval, x, y, z, m["renk"], 0.05 + 0.60 * m["uyanma"])

C = 2600
CICEKLER = []
for i in range(8):
    u = rastgele.random(C) ** 0.6
    aci = rastgele.uniform(0, TAM_TUR, C)
    CICEKLER.append({
        "bx": -1.70 + i * 0.49,
        "bz": rastgele.uniform(-0.6, 0.9),
        "r": 0.30 * u * (0.45 + 0.55 * np.abs(np.cos(aci * 2.5))),
        "aci": aci,
        "renk": karistir(TURUNCU, [TURKUAZ, MAVI, PEMBE][i % 3], u * 1.8),
        "uyanma": 0,
    })

def cicek_ciz(tuval, t):
    for c in CICEKLER:
        c["uyanma"] = uyandir(c["uyanma"], c["bx"], t)
        guc = 0.05 + 0.60 * c["uyanma"]
        acilma = 0.25 + c["uyanma"]
        r = c["r"] * np.sin(acilma)
        x = c["bx"] + r * np.cos(c["aci"])
        y = c["r"] * np.cos(acilma) - 1.15
        z = c["bz"] + r * np.sin(c["aci"])
        ciz(tuval, x, y, z, c["renk"], guc * 0.8)
        sap = np.linspace(-1.4, -1.15, 60)
        renk = np.tile(TURKUAZ, (60, 1))
        ciz(tuval, np.full(60, c["bx"]), sap, np.full(60, c["bz"]), renk, guc)

P = 900
P_X = rastgele.uniform(-2.4, 2.4, P)
P_Y = rastgele.random(P)
P_Z = rastgele.uniform(-2, 1.5, P)
P_HIZ = rastgele.uniform(0.01, 0.05, P)


def isilti_ciz(tuval, t):
    y = -1.4 + 4.6 * ((P_Y + t * P_HIZ) % 1)
    x = P_X + 0.08 * np.sin(t + P_Y * 40)
    guc = 0.5 + 0.5 * np.sin(t * 2 + P_X * 20)
    ciz(tuval, x, y, P_Z, np.tile([110, 210, 255], (P, 1)), guc)


def main():
    pygame.init()
    ekran = pygame.display.set_mode((EN, BOY))
    pygame.display.set_caption("Denizanası Ormanı")
    saat = pygame.time.Clock()

    sabit = np.zeros((EN, BOY, 3), dtype=np.float32)
    deniz_yap(sabit)

    t = 0
    acik = True
    while acik:
        for olay in pygame.event.get():
            if olay.type == pygame.QUIT:
                acik = False
           

       

        tuval = sabit.copy()
        isilti_ciz(tuval, t)
        mercan_ciz(tuval, t)
        cicek_ciz(tuval, t)
        kol_ciz(tuval, t)
        sapka_ciz(tuval, t)
    
       

        resim = np.clip(tuval, 0, 255).astype(np.uint8)
        pygame.surfarray.blit_array(ekran, resim)
        for bol in (4, 14):
            kucuk = pygame.transform.smoothscale(ekran, (EN // bol, BOY // bol))
            buyuk = pygame.transform.smoothscale(kucuk, (EN, BOY))
            ekran.blit(buyuk, (0, 0), special_flags=pygame.BLEND_RGB_ADD)
        pygame.display.flip()
        t += saat.tick(30) / 1000
    pygame.quit()


if __name__ == "__main__":
    main()


