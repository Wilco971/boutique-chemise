"""Assemble la pub « le tube qui passe » à partir des rendus Higgsfield.

Entrées (dossier passé en argument) :
  principal.mp4   plan-séquence Kling 4.0 (12 s, 720x1280, rendu d'origine)
  relais.mp4      plan de remplacement du relais modèle 4 -> modèle 5 (Kling 3.0, rendu d'origine)
  fin.png         image clé de fin (tube face caméra, étiquette fidèle)

Le plan principal déforme le tube vers 7,4 s (relais 4 -> 5) : ce passage est remplacé par
le plan « relais », raccordé aux images les plus proches (SSIM), avec un fondu court.
La vidéo se termine sur l'image clé de fin, tenue 1,5 s, pour que l'étiquette reste nette.

Sorties : MP4 H.264 + WebM VP9 en 1080x1920 sans son, et un poster WebP.
"""
import subprocess, sys, os
import cv2, numpy as np

SRC = sys.argv[1]
OUT = sys.argv[2]
NOM = "gloss-cute-beauty-tube-qui-passe"
W, H, FPS = 1080, 1920, 24
FONDU = 4          # images de fondu à chaque raccord
TENUE = 36         # 1,5 s sur l'image de fin


def lire(path):
    cap = cv2.VideoCapture(path)
    fr = []
    while True:
        ok, f = cap.read()
        if not ok:
            break
        if f.shape[1] != W or f.shape[0] != H:
            f = cv2.resize(f, (W, H), interpolation=cv2.INTER_LANCZOS4)
        fr.append(f)
    return fr


def ssim(a, b):
    a = cv2.cvtColor(cv2.resize(a, (180, 320), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY).astype(np.float32)
    b = cv2.cvtColor(cv2.resize(b, (180, 320), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY).astype(np.float32)
    c1, c2 = 6.5025, 58.5225
    ma, mb = cv2.GaussianBlur(a, (11, 11), 1.5), cv2.GaussianBlur(b, (11, 11), 1.5)
    va = cv2.GaussianBlur(a * a, (11, 11), 1.5) - ma * ma
    vb = cv2.GaussianBlur(b * b, (11, 11), 1.5) - mb * mb
    cov = cv2.GaussianBlur(a * b, (11, 11), 1.5) - ma * mb
    return float((((2 * ma * mb + c1) * (2 * cov + c2)) / ((ma * ma + mb * mb + c1) * (va + vb + c2))).mean())


def meilleur(frames, cible, debut, fin):
    scores = [(ssim(frames[i], cible), i) for i in range(debut, min(fin, len(frames)))]
    return max(scores)


def fondu(a, b, n):
    return [cv2.addWeighted(a[i], 1 - (i + 1) / (n + 1), b[i], (i + 1) / (n + 1), 0) for i in range(n)]


main = lire(os.path.join(SRC, "principal.mp4"))
relais = lire(os.path.join(SRC, "relais.mp4"))
fin = cv2.imread(os.path.join(SRC, "fin.png"))
fin = cv2.resize(fin, (W, H), interpolation=cv2.INTER_AREA)
print("principal", len(main), "relais", len(relais))

s_in, a = meilleur(main, relais[0], int(6.0 * FPS), int(8.0 * FPS))
s_out, b = meilleur(main, relais[-1], int(8.6 * FPS), int(10.6 * FPS))
print(f"raccord entrée {a / FPS:.2f}s (SSIM {s_in:.3f}), sortie {b / FPS:.2f}s (SSIM {s_out:.3f})")

seq = main[:a - FONDU]
seq += fondu(main[a - FONDU:a], relais[:FONDU], FONDU)
seq += relais[FONDU:len(relais) - FONDU]
seq += fondu(relais[len(relais) - FONDU:], main[b:b + FONDU], FONDU)
seq += main[b + FONDU:]
# arrivée sur l'image de fin : fondu de 6 images puis tenue avec très léger zoom
seq += fondu([seq[-1]] * 6, [fin] * 6, 6)
for i in range(TENUE):
    z = 1 + 0.02 * (i / TENUE)
    M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, z)
    seq.append(cv2.warpAffine(fin, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT))
print("durée", len(seq) / FPS, "s")

os.makedirs(OUT, exist_ok=True)
raw = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24",
                        "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-an",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
                        "-movflags", "+faststart", os.path.join(OUT, NOM + ".mp4")], stdin=subprocess.PIPE)
for f in seq:
    raw.stdin.write(f.tobytes())
raw.stdin.close(); raw.wait()

subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(OUT, NOM + ".mp4"), "-an",
                "-c:v", "libvpx-vp9", "-b:v", "0", "-crf", "33", "-row-mt", "1", "-deadline", "good",
                "-cpu-used", "4", os.path.join(OUT, NOM + ".webm")], check=True)

poster = seq[len(seq) - TENUE // 2]
cv2.imwrite(os.path.join(OUT, NOM + "-poster.webp"), poster, [cv2.IMWRITE_WEBP_QUALITY, 86])
print("ok")
