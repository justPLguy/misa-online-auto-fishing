# -*- coding: utf-8 -*-
"""
MisaAutoFishing - automatyczne wedkowanie dla Misa Online (by JustPLGuy)

Jak dziala:
  1. Wciska G (zarzucenie wedki).
  2. Czeka, az na ekranie pojawi sie luk z zielonym polem.
  3. Patrzy tylko na okolice zielonego pola i gdy igla jest w srodku - wciska G.
  4. Odczekuje chwile i zarzuca ponownie. I tak w kolko.

Skrypt NIE czyta pamieci gry i NIE modyfikuje plikow - tylko patrzy na ekran
i wciska G, i to wylacznie wtedy, gdy okno gry jest aktywne.

Okienko z duzym przyciskiem Wlacz/Wylacz. Klawisze (dzialaja tez w grze):
  F6  - wlacz / wylacz
  F9  - zrzut diagnostyczny (gdy cos nie dziala - zapisuje PNG obok programu)
"""
import configparser
import ctypes
import datetime
import os
import sys
import time

import numpy as np

try:
    import mss
    import mss.tools
except ImportError:  # pozwala testowac detekcje bez mss
    mss = None

IS_WIN = sys.platform == "win32"

# ----------------------------------------------------------------- konfiguracja
# Nazwy ustawien sa po angielsku i takie same w kazdym jezyku.
# Komentarze w config.ini sa w jezyku wybranym w programie (przepisywane przy zmianie jezyka,
# wartosci zostaja). Stare polskie nazwy (wersje przed 1.0) sa nadal czytane.

# (sekcja, klucz, domyslna wartosc, stary_polski_klucz, klucz_komentarza)
SETTINGS = [
    ("general", "language", "", "jezyk", "c_lang"),
    ("general", "key_scancode", "0x22", "klawisz_scan", "c_scan"),
    ("general", "wait_after_cast", "1.5", "czekaj_po_rzucie", "c_cast"),
    ("general", "max_wait_for_bite", "45", "max_czekanie_na_branie", "c_maxwait"),
    ("general", "wait_after_hit", "1.0", "czekaj_po_trafieniu", "c_hit"),
    ("general", "wait_after_catch", "2.5", "czekaj_po_zlowieniu", "c_catch"),
    ("general", "reaction_delay_ms", "0", "opoznienie_reakcji_ms", "c_react"),
    ("general", "game_process", "Misa-Win64-Shipping.exe", "proces_gry", "c_proc"),
    ("detection", "search_area", "0.10, 0.02, 0.90, 0.65", "obszar_szukania", "c_area"),
    ("detection", "green_g_min", "65", "zielony_g_min", "c_green"),
    ("detection", "green_g_minus_r", "25", "zielony_g_minus_r", None),
    ("detection", "green_g_minus_b", "40", "zielony_g_minus_b", None),
    ("detection", "needle_brightness_min", "115", "igla_jasnosc_min", "c_needle"),
    ("detection", "min_zone_px", "60", "min_pole_px", "c_zone"),
]

CFG_TEXT = {
    "en": {
        "head": "MisaAutoFishing - settings. Edit, save and restart the program.",
        "c_lang": "program language, remembered from your last choice (de, en, es, fr, ko, pl, pt, ro, ru, tr, zh)\nleave it empty to see the language picker again on the next start",
        "c_scan": "scan code of the fishing key (G = 0x22)",
        "c_cast": "seconds to wait after casting before looking for the bar",
        "c_maxwait": "cast again if there is no bite after this many seconds",
        "c_hit": "seconds to wait after a hit before checking whether the bar is gone",
        "c_catch": "seconds to wait after a catch before casting again",
        "c_react": "extra delay (ms) before pressing G when the needle is in the green zone\n0 = instantly. Increase it if G is pressed too early (needle at the edge).",
        "c_proc": "game process name",
        "c_area": "where to look for the bar, as a fraction of the game window: x0, y0, x1, y1",
        "c_green": "green zone color: G >= min, G-R >= ..., G-B >= ...",
        "c_needle": "needle = pixel with brightness (max of R, G, B) at least this",
        "c_zone": "minimum number of green pixels (image scaled down 2x) to count as the bar",
    },
    "pl": {
        "head": "MisaAutoFishing - ustawienia. Zmieniasz, zapisujesz, uruchamiasz program ponownie.",
        "c_lang": "język programu, zapamiętany z ostatniego wyboru (de, en, es, fr, ko, pl, pt, ro, ru, tr, zh)\nzostaw puste, żeby przy następnym starcie znów zobaczyć wybór języka",
        "c_scan": "kod skanu klawisza wędki (G = 0x22)",
        "c_cast": "ile sekund czekać po zarzuceniu, zanim zaczniemy szukać paska",
        "c_maxwait": "po ilu sekundach bez brania zarzucić jeszcze raz",
        "c_hit": "ile sekund czekać po trafieniu, zanim sprawdzimy, czy pasek zniknął",
        "c_catch": "ile sekund czekać po złowieniu, zanim zarzucimy ponownie",
        "c_react": "dodatkowe opóźnienie (ms) wciśnięcia G, gdy igła jest w zielonym\n0 = od razu. Zwiększ, jeśli wciska za wcześnie (igła przy krawędzi).",
        "c_proc": "nazwa procesu gry",
        "c_area": "obszar szukania paska jako ułamek okna gry: x0, y0, x1, y1",
        "c_green": "kolor zielonego pola: G >= min, G-R >= ..., G-B >= ...",
        "c_needle": "igła = piksel o jasności (max z R, G, B) co najmniej tyle",
        "c_zone": "minimalna liczba zielonych pikseli (obraz zmniejszony 2x), żeby uznać, że to pasek",
    },
    "de": {
        "head": "MisaAutoFishing - Einstellungen. Ändern, speichern und das Programm neu starten.",
        "c_lang": "Sprache des Programms, aus deiner letzten Auswahl gespeichert (de, en, es, fr, ko, pl, pt, ro, ru, tr, zh)\nleer lassen, um beim nächsten Start wieder die Sprachauswahl zu sehen",
        "c_scan": "Scancode der Angeltaste (G = 0x22)",
        "c_cast": "Sekunden Wartezeit nach dem Auswerfen, bevor nach der Leiste gesucht wird",
        "c_maxwait": "nach so vielen Sekunden ohne Biss erneut auswerfen",
        "c_hit": "Sekunden Wartezeit nach einem Treffer, bevor geprüft wird, ob die Leiste weg ist",
        "c_catch": "Sekunden Wartezeit nach einem Fang, bevor erneut ausgeworfen wird",
        "c_react": "zusätzliche Verzögerung (ms) vor dem Drücken von G, wenn die Nadel im grünen Bereich ist\n0 = sofort. Erhöhen, wenn G zu früh gedrückt wird (Nadel am Rand).",
        "c_proc": "Prozessname des Spiels",
        "c_area": "Suchbereich für die Leiste als Anteil des Spielfensters: x0, y0, x1, y1",
        "c_green": "Farbe des grünen Bereichs: G >= min, G-R >= ..., G-B >= ...",
        "c_needle": "Nadel = Pixel mit einer Helligkeit (Maximum von R, G, B) von mindestens diesem Wert",
        "c_zone": "Mindestanzahl grüner Pixel (Bild 2x verkleinert), damit es als Leiste gilt",
    },
    "es": {
        "head": "MisaAutoFishing - ajustes. Edita, guarda y reinicia el programa.",
        "c_lang": "idioma del programa, guardado de tu última elección (de, en, es, fr, ko, pl, pt, ro, ru, tr, zh)\ndéjalo vacío para volver a ver el selector de idioma en el próximo inicio",
        "c_scan": "código de escaneo de la tecla de pesca (G = 0x22)",
        "c_cast": "segundos de espera tras lanzar antes de buscar la barra",
        "c_maxwait": "volver a lanzar si no pica tras estos segundos",
        "c_hit": "segundos de espera tras un acierto antes de comprobar si la barra desapareció",
        "c_catch": "segundos de espera tras una captura antes de volver a lanzar",
        "c_react": "retraso extra (ms) antes de pulsar G cuando la aguja está en la zona verde\n0 = al instante. Auméntalo si pulsa demasiado pronto (aguja en el borde).",
        "c_proc": "nombre del proceso del juego",
        "c_area": "zona donde buscar la barra, como fracción de la ventana del juego: x0, y0, x1, y1",
        "c_green": "color de la zona verde: G >= min, G-R >= ..., G-B >= ...",
        "c_needle": "aguja = píxel con un brillo (máximo de R, G, B) de al menos este valor",
        "c_zone": "número mínimo de píxeles verdes (imagen reducida 2x) para considerarlo la barra",
    },
    "fr": {
        "head": "MisaAutoFishing - paramètres. Modifie, enregistre et redémarre le programme.",
        "c_lang": "langue du programme, mémorisée depuis ton dernier choix (de, en, es, fr, ko, pl, pt, ro, ru, tr, zh)\nlaisse vide pour revoir le choix de la langue au prochain démarrage",
        "c_scan": "code de balayage de la touche de pêche (G = 0x22)",
        "c_cast": "secondes d'attente après le lancer avant de chercher la barre",
        "c_maxwait": "relancer s'il n'y a pas de touche après ce nombre de secondes",
        "c_hit": "secondes d'attente après une réussite avant de vérifier si la barre a disparu",
        "c_catch": "secondes d'attente après une prise avant de relancer",
        "c_react": "délai supplémentaire (ms) avant d'appuyer sur G quand l'aiguille est dans la zone verte\n0 = immédiatement. Augmente-le si G est pressé trop tôt (aiguille au bord).",
        "c_proc": "nom du processus du jeu",
        "c_area": "zone de recherche de la barre, en fraction de la fenêtre du jeu : x0, y0, x1, y1",
        "c_green": "couleur de la zone verte : G >= min, G-R >= ..., G-B >= ...",
        "c_needle": "aiguille = pixel dont la luminosité (max de R, G, B) atteint au moins cette valeur",
        "c_zone": "nombre minimal de pixels verts (image réduite 2x) pour considérer que c'est la barre",
    },
    "ko": {
        "head": "MisaAutoFishing - 설정. 수정하고 저장한 뒤 프로그램을 다시 실행하세요.",
        "c_lang": "프로그램 언어 - 마지막으로 선택한 언어가 저장됩니다 (de, en, es, fr, ko, pl, pt, ro, ru, tr, zh)\n비워 두면 다음 실행 때 언어 선택 창이 다시 나타납니다",
        "c_scan": "낚시 키의 스캔 코드 (G = 0x22)",
        "c_cast": "낚싯대를 던진 뒤 게이지를 찾기 전까지 기다리는 시간(초)",
        "c_maxwait": "이 시간(초) 동안 입질이 없으면 다시 던집니다",
        "c_hit": "성공 후 게이지가 사라졌는지 확인하기 전까지 기다리는 시간(초)",
        "c_catch": "낚은 뒤 다시 던지기 전까지 기다리는 시간(초)",
        "c_react": "바늘이 초록색 구간에 들어왔을 때 G를 누르기 전 추가 지연(ms)\n0 = 즉시. 너무 일찍 누르면(바늘이 가장자리일 때) 값을 늘리세요.",
        "c_proc": "게임 프로세스 이름",
        "c_area": "게이지를 찾을 영역 (게임 창 대비 비율): x0, y0, x1, y1",
        "c_green": "초록색 구간 색상: G >= min, G-R >= ..., G-B >= ...",
        "c_needle": "바늘 = 밝기(R, G, B 중 최댓값)가 이 값 이상인 픽셀",
        "c_zone": "게이지로 인식하기 위한 최소 초록색 픽셀 수 (2배 축소 이미지 기준)",
    },
    "pt": {
        "head": "MisaAutoFishing - configurações. Edite, salve e reinicie o programa.",
        "c_lang": "idioma do programa, salvo a partir da sua última escolha (de, en, es, fr, ko, pl, pt, ro, ru, tr, zh)\ndeixe vazio para ver a escolha de idioma de novo na próxima inicialização",
        "c_scan": "código de varredura da tecla de pesca (G = 0x22)",
        "c_cast": "segundos de espera após lançar antes de procurar a barra",
        "c_maxwait": "lançar de novo se não houver fisgada após estes segundos",
        "c_hit": "segundos de espera após um acerto antes de verificar se a barra sumiu",
        "c_catch": "segundos de espera após uma captura antes de lançar de novo",
        "c_react": "atraso extra (ms) antes de pressionar G quando a agulha está na área verde\n0 = imediatamente. Aumente se o G for pressionado cedo demais (agulha na borda).",
        "c_proc": "nome do processo do jogo",
        "c_area": "área de busca da barra, como fração da janela do jogo: x0, y0, x1, y1",
        "c_green": "cor da área verde: G >= min, G-R >= ..., G-B >= ...",
        "c_needle": "agulha = pixel com brilho (máximo de R, G, B) de pelo menos este valor",
        "c_zone": "número mínimo de pixels verdes (imagem reduzida 2x) para considerar que é a barra",
    },
    "ro": {
        "head": "MisaAutoFishing - setări. Modifici, salvezi și repornești programul.",
        "c_lang": "limba programului, salvată din ultima ta alegere (de, en, es, fr, ko, pl, pt, ro, ru, tr, zh)\nlasă gol ca să vezi din nou alegerea limbii la următoarea pornire",
        "c_scan": "codul de scanare al tastei de pescuit (G = 0x22)",
        "c_cast": "secunde de așteptare după aruncare înainte de a căuta bara",
        "c_maxwait": "aruncă din nou dacă peștele nu mușcă după atâtea secunde",
        "c_hit": "secunde de așteptare după o reușită înainte de a verifica dacă bara a dispărut",
        "c_catch": "secunde de așteptare după o captură înainte de a arunca din nou",
        "c_react": "întârziere suplimentară (ms) înainte de a apăsa G când acul este în zona verde\n0 = imediat. Mărește valoarea dacă G este apăsat prea devreme (acul la margine).",
        "c_proc": "numele procesului jocului",
        "c_area": "zona în care se caută bara, ca fracție din fereastra jocului: x0, y0, x1, y1",
        "c_green": "culoarea zonei verzi: G >= min, G-R >= ..., G-B >= ...",
        "c_needle": "ac = pixel cu luminozitatea (maximul dintre R, G, B) de cel puțin această valoare",
        "c_zone": "numărul minim de pixeli verzi (imagine micșorată de 2x) ca să fie considerată bara",
    },
    "ru": {
        "head": "MisaAutoFishing - настройки. Измените, сохраните и перезапустите программу.",
        "c_lang": "язык программы, сохраняется из последнего выбора (de, en, es, fr, ko, pl, pt, ro, ru, tr, zh)\nоставьте пустым, чтобы при следующем запуске снова увидеть выбор языка",
        "c_scan": "скан-код клавиши рыбалки (G = 0x22)",
        "c_cast": "сколько секунд ждать после заброса, прежде чем искать шкалу",
        "c_maxwait": "забросить снова, если нет поклёвки столько секунд",
        "c_hit": "сколько секунд ждать после попадания, прежде чем проверить, исчезла ли шкала",
        "c_catch": "сколько секунд ждать после улова, прежде чем забросить снова",
        "c_react": "дополнительная задержка (мс) перед нажатием G, когда стрелка в зелёной зоне\n0 = сразу. Увеличьте, если G нажимается слишком рано (стрелка у края).",
        "c_proc": "имя процесса игры",
        "c_area": "область поиска шкалы в долях окна игры: x0, y0, x1, y1",
        "c_green": "цвет зелёной зоны: G >= min, G-R >= ..., G-B >= ...",
        "c_needle": "стрелка = пиксель с яркостью (максимум из R, G, B) не ниже этого значения",
        "c_zone": "минимальное число зелёных пикселей (изображение уменьшено в 2 раза), чтобы считать это шкалой",
    },
    "tr": {
        "head": "MisaAutoFishing - ayarlar. Düzenle, kaydet ve programı yeniden başlat.",
        "c_lang": "program dili, son seçiminden kaydedilir (de, en, es, fr, ko, pl, pt, ro, ru, tr, zh)\nbir sonraki açılışta dil seçimini yeniden görmek için boş bırak",
        "c_scan": "olta tuşunun tarama kodu (G = 0x22)",
        "c_cast": "oltayı attıktan sonra çubuğu aramadan önce beklenecek saniye",
        "c_maxwait": "bu kadar saniye vurgun olmazsa oltayı yeniden at",
        "c_hit": "isabetten sonra çubuğun kaybolup kaybolmadığını kontrol etmeden önce beklenecek saniye",
        "c_catch": "balık tutulduktan sonra oltayı yeniden atmadan önce beklenecek saniye",
        "c_react": "iğne yeşil alandayken G'ye basmadan önceki ek gecikme (ms)\n0 = hemen. G çok erken basılıyorsa (iğne kenardayken) artır.",
        "c_proc": "oyun işleminin adı",
        "c_area": "çubuğun aranacağı alan, oyun penceresinin oranı olarak: x0, y0, x1, y1",
        "c_green": "yeşil alanın rengi: G >= min, G-R >= ..., G-B >= ...",
        "c_needle": "iğne = parlaklığı (R, G, B'nin en büyüğü) en az bu değer olan piksel",
        "c_zone": "çubuk sayılması için gereken en az yeşil piksel sayısı (görüntü 2 kat küçültülmüş)",
    },
    "zh": {
        "head": "MisaAutoFishing - 設定。修改並儲存後，請重新啟動程式。",
        "c_lang": "程式語言，會記住你上次的選擇（de, en, es, fr, ko, pl, pt, ro, ru, tr, zh）\n留空則下次啟動時會再次顯示語言選擇",
        "c_scan": "釣魚按鍵的掃描碼（G = 0x22）",
        "c_cast": "拋竿後開始尋找量條前的等待秒數",
        "c_maxwait": "超過此秒數仍未上鉤時重新拋竿",
        "c_hit": "命中後檢查量條是否消失前的等待秒數",
        "c_catch": "釣到魚後再次拋竿前的等待秒數",
        "c_react": "指針進入綠色區域後按下 G 前的額外延遲（毫秒）\n0 = 立即。若太早按下（指針在邊緣）請調高此值。",
        "c_proc": "遊戲程序名稱",
        "c_area": "尋找量條的範圍，以遊戲視窗比例表示：x0, y0, x1, y1",
        "c_green": "綠色區域的顏色：G >= min, G-R >= ..., G-B >= ...",
        "c_needle": "指針 = 亮度（R、G、B 的最大值）至少為此值的像素",
        "c_zone": "判定為量條所需的最少綠色像素數（影像縮小 2 倍）",
    },
}


class Cfg:
    pass


def app_dir():
    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))


def cfg_path():
    return os.path.join(app_dir(), "config.ini")


def read_cfg_values(path=None):
    """Czyta wartosci z config.ini (nowe angielskie nazwy albo stare polskie)."""
    path = path or cfg_path()
    vals = {key: default for _, key, default, _, _ in SETTINGS}
    if not os.path.exists(path):
        return vals
    cp = configparser.ConfigParser(inline_comment_prefixes=(";", "#"), interpolation=None)
    cp.read(path, encoding="utf-8-sig")
    found = {}
    for sec in cp.sections():
        for k, v in cp[sec].items():
            found[k.strip().lower()] = v.strip()
    for _, key, _, legacy, _ in SETTINGS:
        if key in found:
            vals[key] = found[key]
        elif legacy in found:
            vals[key] = found[legacy]
    return vals


def render_cfg(vals, lang):
    t = CFG_TEXT.get(lang, CFG_TEXT["en"])
    out = [f"; {t['head']}", ""]
    section = None
    for sec, key, _, _, ckey in SETTINGS:
        if sec != section:
            if section is not None:
                out.append("")
            out.append(f"[{sec}]")
            section = sec
        if ckey:
            out += ["; " + line for line in t[ckey].split("\n")]
        out.append(f"{key} = {vals[key]}")
    return "\n".join(out) + "\n"


def write_cfg(lang):
    """Zapisuje config.ini z komentarzami w danym jezyku, zachowujac wartosci gracza."""
    path = cfg_path()
    vals = read_cfg_values(path)
    vals["language"] = lang  # zapamiętaj wybrany język
    text = render_cfg(vals, lang)
    try:
        with open(path, "r", encoding="utf-8-sig") as f:
            if f.read() == text:
                return
    except OSError:
        pass
    try:
        with open(path, "w", encoding="utf-8-sig", newline="\r\n") as f:
            f.write(text)
    except OSError:
        pass  # np. folder tylko do odczytu - program i tak dziala na wartosciach


def parse_cfg(vals):
    c = Cfg()
    c.scan = int(vals["key_scancode"], 0)
    c.cast_wait = float(vals["wait_after_cast"])
    c.max_wait = float(vals["max_wait_for_bite"])
    c.after_hit = float(vals["wait_after_hit"])
    c.after_catch = float(vals["wait_after_catch"])
    c.react_ms = float(vals["reaction_delay_ms"])
    c.proc = vals["game_process"]
    c.area = [float(v) for v in vals["search_area"].split(",")]
    if len(c.area) != 4:
        raise ValueError("search_area: x0, y0, x1, y1")
    c.g_min = int(vals["green_g_min"])
    c.g_r = int(vals["green_g_minus_r"])
    c.g_b = int(vals["green_g_minus_b"])
    c.needle_min = int(vals["needle_brightness_min"])
    c.min_zone = int(vals["min_zone_px"])
    return c


def load_cfg(lang="en"):
    write_cfg(lang)
    return parse_cfg(read_cfg_values())


def default_cfg():
    return parse_cfg({key: default for _, key, default, _, _ in SETTINGS})


# ------------------------------------------------------------------- detekcja
# Obrazy: tablice numpy HxWx3 w kolejnosci BGR (tak zwraca mss).

def green_mask(bgr, cfg):
    b = bgr[..., 0].astype(np.int16)
    g = bgr[..., 1].astype(np.int16)
    r = bgr[..., 2].astype(np.int16)
    return (g >= cfg.g_min) & (g - r >= cfg.g_r) & (g - b >= cfg.g_b)


def bright_mask(bgr, cfg):
    return bgr.max(axis=2) >= cfg.needle_min


def bar_mask(bgr):
    mx = bgr.max(axis=2).astype(np.int16)
    mn = bgr.min(axis=2).astype(np.int16)
    return (mx >= 30) & (mx <= 110) & (mx - mn <= 40)


def find_zone(bgr, cfg, cell=8):
    """Szuka zielonego pola. Zwraca (x0, y0, x1, y1, liczba_px) albo None."""
    green = green_mask(bgr, cfg)
    h, w = green.shape
    H, W = h // cell * cell, w // cell * cell
    if H == 0 or W == 0 or green.sum() < cfg.min_zone:
        return None
    cnt = green[:H, :W].reshape(H // cell, cell, W // cell, cell).sum(axis=(1, 3))
    cy, cx = np.unravel_index(np.argmax(cnt), cnt.shape)
    if cnt[cy, cx] < cell * cell * 0.4:
        return None
    x0, y0 = cx * cell, cy * cell
    x1, y1 = x0 + cell, y0 + cell
    for _ in range(12):  # rozrastanie prostokata po spojnym zielonym
        pad = cell
        sx0, sy0 = max(0, x0 - pad), max(0, y0 - pad)
        sx1, sy1 = min(w, x1 + pad), min(h, y1 + pad)
        ys, xs = np.nonzero(green[sy0:sy1, sx0:sx1])
        n = (sx0 + xs.min(), sy0 + ys.min(), sx0 + xs.max() + 1, sy0 + ys.max() + 1)
        if n == (x0, y0, x1, y1):
            break
        x0, y0, x1, y1 = n
    count = int(green[y0:y1, x0:x1].sum())
    area = (x1 - x0) * (y1 - y0)
    if count < cfg.min_zone or count / area < 0.25 or min(x1 - x0, y1 - y0) < 6:
        return None
    # wokol zielonego pola musi byc ciemny pasek
    m = max(4, (x1 - x0) // 6)
    ex0, ey0, ex1, ey1 = max(0, x0 - m), max(0, y0 - m), min(w, x1 + m), min(h, y1 + m)
    ring = ~green[ey0:ey1, ex0:ex1]
    barfrac = (bar_mask(bgr[ey0:ey1, ex0:ex1]) & ring).sum() / max(1, ring.sum())
    if barfrac < 0.12:
        return None
    return x0, y0, x1, y1, count


def _near(m, k, axis, sign):
    """True tam, gdzie w odleglosci 1..k w danym kierunku jest True w m."""
    out = np.zeros_like(m)
    h, w = m.shape
    for d in range(1, k + 1):
        if axis == 1:
            if d >= w:
                break
            if sign > 0:
                out[:, :w - d] |= m[:, d:]
            else:
                out[:, d:] |= m[:, :w - d]
        else:
            if d >= h:
                break
            if sign > 0:
                out[:h - d, :] |= m[d:, :]
            else:
                out[d:, :] |= m[:h - d, :]
    return out


def needle_in_green(bgr, cfg, k, min_px):
    """Zwraca (trafienie?, liczba_zielonych_px, liczba_px_igly_w_zielonym)."""
    green = green_mask(bgr, cfg)
    needle = bright_mask(bgr, cfg) & ~green
    if not needle.any():
        return False, int(green.sum()), 0
    lr = _near(green, k, 1, -1) & _near(green, k, 1, +1)
    ud = _near(green, k, 0, -1) & _near(green, k, 0, +1)
    hit = int((needle & (lr | ud)).sum())
    return hit >= min_px, int(green.sum()), hit


# ------------------------------------------------------------- Windows / WinAPI

if IS_WIN:
    import ctypes.wintypes as wt

    user32 = ctypes.WinDLL("user32", use_last_error=True)
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(2)
    except Exception:
        try:
            user32.SetProcessDPIAware()
        except Exception:
            pass
    try:
        ctypes.windll.winmm.timeBeginPeriod(1)
    except Exception:
        pass

    user32.GetForegroundWindow.restype = wt.HWND
    kernel32.GetConsoleWindow.restype = wt.HWND
    kernel32.OpenProcess.restype = wt.HANDLE

    ULONG_PTR = ctypes.c_size_t

    class KEYBDINPUT(ctypes.Structure):
        _fields_ = [("wVk", wt.WORD), ("wScan", wt.WORD), ("dwFlags", wt.DWORD),
                    ("time", wt.DWORD), ("dwExtraInfo", ULONG_PTR)]

    class MOUSEINPUT(ctypes.Structure):
        _fields_ = [("dx", wt.LONG), ("dy", wt.LONG), ("mouseData", wt.DWORD),
                    ("dwFlags", wt.DWORD), ("time", wt.DWORD), ("dwExtraInfo", ULONG_PTR)]

    class _INPUTUNION(ctypes.Union):
        _fields_ = [("ki", KEYBDINPUT), ("mi", MOUSEINPUT)]

    class INPUT(ctypes.Structure):
        _fields_ = [("type", wt.DWORD), ("u", _INPUTUNION)]

    WNDENUMPROC = ctypes.WINFUNCTYPE(wt.BOOL, wt.HWND, wt.LPARAM)

    def _send_scan(scan, up):
        flags = 0x0008 | (0x0002 if up else 0)  # SCANCODE | KEYUP
        inp = INPUT(type=1, u=_INPUTUNION(ki=KEYBDINPUT(0, scan, flags, 0, 0)))
        user32.SendInput(1, ctypes.byref(inp), ctypes.sizeof(INPUT))

    def press_key(scan, hold=0.05):
        _send_scan(scan, False)
        time.sleep(hold)
        _send_scan(scan, True)

    def key_down(vk):
        return bool(user32.GetAsyncKeyState(vk) & 0x8000)

    def _proc_name(pid):
        h = kernel32.OpenProcess(0x1000, False, pid)  # QUERY_LIMITED_INFORMATION
        if not h:
            return ""
        try:
            buf = ctypes.create_unicode_buffer(1024)
            n = wt.DWORD(1024)
            if kernel32.QueryFullProcessImageNameW(h, 0, buf, ctypes.byref(n)):
                return os.path.basename(buf.value)
            return ""
        finally:
            kernel32.CloseHandle(h)

    def find_game_window(proc):
        found = []
        own = kernel32.GetConsoleWindow()

        def cb(hwnd, lp):
            if hwnd == own or not user32.IsWindowVisible(hwnd):
                return True
            pid = wt.DWORD()
            user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
            if _proc_name(pid.value).lower() == proc.lower():
                r = wt.RECT()
                user32.GetClientRect(hwnd, ctypes.byref(r))
                if r.right > 300 and r.bottom > 200:
                    found.append((r.right * r.bottom, hwnd))
            return True

        user32.EnumWindows(WNDENUMPROC(cb), 0)
        return max(found)[1] if found else None

    def client_rect(hwnd):
        r = wt.RECT()
        if not user32.GetClientRect(hwnd, ctypes.byref(r)):
            return None
        p = wt.POINT(0, 0)
        user32.ClientToScreen(hwnd, ctypes.byref(p))
        return p.x, p.y, r.right, r.bottom

    def is_window(hwnd):
        return bool(hwnd) and bool(user32.IsWindow(hwnd))

    def foreground():
        return user32.GetForegroundWindow()

    def set_title(t):
        kernel32.SetConsoleTitleW(t)


VK_F6, VK_F9, VK_F10 = 0x75, 0x78, 0x79


class Hotkeys:
    def __init__(self):
        self.prev = {}

    def pressed(self, vk):
        d = key_down(vk)
        was = self.prev.get(vk, False)
        self.prev[vk] = d
        return d and not was


# ---------------------------------------------------------------------- logika

def _mss_factory():
    """Nowe mss ma mss.MSS, stare tylko mss.mss."""
    return getattr(mss, "MSS", None) or mss.mss


def grab(sct, left, top, width, height):
    shot = sct.grab({"left": int(left), "top": int(top), "width": int(width), "height": int(height)})
    return np.asarray(shot)[:, :, :3]  # BGRA -> BGR


def search_region(rect, cfg):
    cx, cy, cw, ch = rect
    a = cfg.area
    x0, y0 = cx + int(cw * a[0]), cy + int(ch * a[1])
    x1, y1 = cx + int(cw * a[2]), cy + int(ch * a[3])
    return x0, y0, max(16, x1 - x0), max(16, y1 - y0)


def locate_zone(sct, rect, cfg):
    """Szuka zielonego pola w obszarze szukania. Zwraca ROI ekranu + parametry."""
    x0, y0, w, h = search_region(rect, cfg)
    img = grab(sct, x0, y0, w, h)[::2, ::2]
    z = find_zone(img, cfg)
    if not z:
        return None
    zx0, zy0, zx1, zy1, cnt = z
    zx0, zy0, zx1, zy1 = x0 + zx0 * 2, y0 + zy0 * 2, x0 + zx1 * 2, y0 + zy1 * 2
    zw, zh = zx1 - zx0, zy1 - zy0
    k = max(8, int(0.2 * min(zw, zh)))          # zasieg "kanapki" wokol igly
    min_px = max(5, int(0.1 * min(zw, zh)))     # ile px igly musi byc w zielonym
    pad = k + 6
    roi = (zx0 - pad, zy0 - pad, zw + 2 * pad, zh + 2 * pad)
    return roi, k, min_px


def debug_dump(sct, rect, cfg):
    ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    base = os.path.join(app_dir(), "debug_" + ts)
    cx, cy, cw, ch = rect
    img = grab(sct, cx, cy, cw, ch)
    rgb = np.ascontiguousarray(img[:, :, ::-1])
    mss.tools.to_png(rgb.tobytes(), (cw, ch), output=base + ".png")
    over = (rgb * 0.35).astype(np.uint8)
    over[bar_mask(img)] = (40, 40, 160)
    over[bright_mask(img, cfg)] = (200, 60, 60)
    over[green_mask(img, cfg)] = (0, 255, 0)
    sx0, sy0, sw, sh = search_region(rect, cfg)
    sx0, sy0 = sx0 - cx, sy0 - cy
    over[sy0, sx0:sx0 + sw] = over[sy0 + sh - 1, sx0:sx0 + sw] = (255, 255, 0)
    over[sy0:sy0 + sh, sx0] = over[sy0:sy0 + sh, sx0 + sw - 1] = (255, 255, 0)
    mss.tools.to_png(np.ascontiguousarray(over).tobytes(), (cw, ch), output=base + "_maski.png")
    found = locate_zone(sct, rect, cfg)
    return os.path.basename(base) + ".png", bool(found)


# ------------------------------------------------------------------ bot (watek)

import threading


class Bot(threading.Thread):
    """Petla wedkowania w tle. GUI tylko czyta .active i .note."""

    def __init__(self, cfg):
        super().__init__(daemon=True)
        self.cfg = cfg
        self.active = False
        self.note = None  # (klucz_tlumaczenia, parametry) albo None
        self.stop = False
        self.error = None
        self._toggle_req = False

    def toggle(self):
        self._toggle_req = True

    def run(self):
        try:
            self._loop()
        except Exception:
            import traceback
            self.error = traceback.format_exc()

    def _loop(self):
        cfg = self.cfg
        keys = Hotkeys()
        state, deadline = "IDLE", 0.0
        hwnd, last_find = None, 0.0
        warned = None
        roi = k = min_px = None
        base_green = 0
        gone_since = None
        track_start = 0.0

        with _mss_factory()() as sct:
            while not self.stop:
                now = time.perf_counter()

                if not is_window(hwnd) and now - last_find > 1.0:
                    hwnd, last_find = find_game_window(cfg.proc), now
                rect = client_rect(hwnd) if is_window(hwnd) else None

                if keys.pressed(VK_F9):
                    if rect:
                        fname, ok = debug_dump(sct, rect, cfg)
                        self.note = ("dump", {"file": fname, "ok": ok})
                    else:
                        self.note = ("no_dump", {})

                if keys.pressed(VK_F6) or self._toggle_req:
                    self._toggle_req = False
                    self.active = not self.active
                    state, warned, self.note = ("CAST" if self.active else "IDLE"), None, None

                if not self.active:
                    time.sleep(0.03)
                    continue
                if not rect:
                    if warned != "nogame":
                        warned = "nogame"
                        self.note = ("no_game", {})
                    time.sleep(0.3)
                    continue
                if foreground() != hwnd:
                    if warned != "focus":
                        warned = "focus"
                        self.note = ("wait_focus", {})
                    time.sleep(0.1)
                    continue
                if warned:
                    warned = None
                    self.note = None
                    if state in ("TRACK", "RECHECK", "AFTER_HIT"):
                        state = "COOLDOWN"
                        deadline = now + cfg.after_catch

                # ---------------- maszyna stanow
                if state == "CAST":
                    press_key(cfg.scan)
                    state, deadline = "WAIT_CAST", now + cfg.cast_wait

                elif state == "WAIT_CAST":
                    if now >= deadline:
                        state, deadline = "SEARCH", now + cfg.max_wait
                    time.sleep(0.02)

                elif state in ("SEARCH", "RECHECK"):
                    found = locate_zone(sct, rect, cfg)
                    if found:
                        roi, k, min_px = found
                        img = grab(sct, *roi)
                        _, base_green, _ = needle_in_green(img, cfg, k, min_px)
                        gone_since, track_start = None, now
                        state = "TRACK"
                    elif now >= deadline:
                        if state == "SEARCH":
                            state = "CAST"
                        else:
                            state, deadline = "COOLDOWN", now + cfg.after_catch
                    else:
                        time.sleep(0.03)

                elif state == "TRACK":
                    img = grab(sct, *roi)
                    hit, gcount, _ = needle_in_green(img, cfg, k, min_px)
                    if hit:
                        if cfg.react_ms > 0:
                            time.sleep(cfg.react_ms / 1000.0)
                        press_key(cfg.scan)
                        state, deadline = "AFTER_HIT", now + cfg.after_hit
                    elif gcount < base_green * 0.25:
                        if gone_since is None:
                            gone_since = now
                        elif now - gone_since > 0.35:
                            state, deadline = "RECHECK", now + 1.0
                    else:
                        gone_since = None
                        if now - track_start > 15:
                            state, deadline = "RECHECK", now + 1.0

                elif state == "AFTER_HIT":
                    if now >= deadline:
                        state, deadline = "RECHECK", now + 1.0
                    time.sleep(0.02)

                elif state == "COOLDOWN":
                    if now >= deadline:
                        state = "CAST"
                    time.sleep(0.02)


# ------------------------------------------------------------------- jezyki

DISCORD_PL = "https://discord.com/invite/SbtwHHzFNU"

# kolejnosc i nazwy jak w menu jezyka w grze
LANGS = [
    ("de", "Deutsch"), ("en", "English"), ("es", "Español"), ("fr", "Français"),
    ("ko", "한국어"), ("pl", "Polski"), ("pt", "Português"), ("ro", "Română"),
    ("ru", "русский"), ("tr", "Türkçe"), ("zh", "繁體中文"),
]

T = {
    "pl": {
        "on": "AUTOMATYCZNY POŁÓW JEST WŁĄCZONY", "on_sub": "Aby wyłączyć, wciśnij F6",
        "on_game": "Gra musi być włączona, a jej okno aktywne - inaczej połów stoi.",
        "off": "AUTOMATYCZNY POŁÓW JEST WYŁĄCZONY", "off_sub": "Aby włączyć automatyczny połów, wciśnij F6",
        "btn_stop": "WYŁĄCZ  (F6)", "btn_start": "WŁĄCZ  (F6)",
        "energy": "Sprawdzaj energię profesji w menu profesji (domyślnie K). Przy 0 energii postać nie będzie łowić ryb.",
        "ontop": "Zawsze na wierzchu",
        "footer": "Stań nad wodą i kliknij w okno gry.   F6 = włącz / wyłącz   F9 = zrzut diagnostyczny",
        "no_game": "Nie widzę gry - uruchom Misa Online.",
        "wait_focus": "Czekam, aż klikniesz w okno gry.",
        "no_dump": "Nie widzę okna gry - nie zrobię zrzutu.",
        "dump": "Zapisano {file} - pasek wykryty: {yn}", "yes": "TAK", "no": "NIE",
        "cfg_err": "Błąd w config.ini:", "err": "MisaAutoFishing - błąd",
        "discord": "Dołącz do Discorda Misa Online Polska",
    },
    "en": {
        "on": "AUTO FISHING IS ON", "on_sub": "Press F6 to turn it off",
        "on_game": "The game must be running with its window active - otherwise fishing pauses.",
        "off": "AUTO FISHING IS OFF", "off_sub": "Press F6 to turn on auto fishing",
        "btn_stop": "TURN OFF  (F6)", "btn_start": "TURN ON  (F6)",
        "energy": "Keep an eye on your profession energy in the profession menu (K by default). At 0 energy your character won't fish.",
        "ontop": "Always on top",
        "footer": "Stand by the water and click the game window.   F6 = on / off   F9 = diagnostic screenshot",
        "no_game": "Game not found - start Misa Online.",
        "wait_focus": "Waiting for you to click the game window.",
        "no_dump": "Game window not found - can't take a screenshot.",
        "dump": "Saved {file} - bar detected: {yn}", "yes": "YES", "no": "NO",
        "cfg_err": "Error in config.ini:", "err": "MisaAutoFishing - error",
    },
    "de": {
        "on": "AUTOMATISCHES ANGELN IST AKTIVIERT", "on_sub": "Zum Deaktivieren F6 drücken",
        "on_game": "Das Spiel muss laufen und sein Fenster aktiv sein - sonst pausiert das Angeln.",
        "off": "AUTOMATISCHES ANGELN IST DEAKTIVIERT", "off_sub": "Zum Aktivieren des automatischen Angelns F6 drücken",
        "btn_stop": "AUSSCHALTEN  (F6)", "btn_start": "EINSCHALTEN  (F6)",
        "energy": "Behalte deine Berufsenergie im Berufsmenü im Blick (standardmäßig K). Bei 0 Energie kann deine Figur nicht angeln.",
        "ontop": "Immer im Vordergrund",
        "footer": "Stell dich ans Wasser und klicke ins Spielfenster.   F6 = an / aus   F9 = Diagnose-Screenshot",
        "no_game": "Spiel nicht gefunden - starte Misa Online.",
        "wait_focus": "Warte, bis du ins Spielfenster klickst.",
        "no_dump": "Spielfenster nicht gefunden - kein Screenshot möglich.",
        "dump": "Gespeichert: {file} - Leiste erkannt: {yn}", "yes": "JA", "no": "NEIN",
        "cfg_err": "Fehler in config.ini:", "err": "MisaAutoFishing - Fehler",
    },
    "es": {
        "on": "PESCA AUTOMÁTICA ACTIVADA", "on_sub": "Pulsa F6 para desactivarla",
        "on_game": "El juego debe estar abierto y su ventana activa; si no, la pesca se detiene.",
        "off": "PESCA AUTOMÁTICA DESACTIVADA", "off_sub": "Pulsa F6 para activar la pesca automática",
        "btn_stop": "DESACTIVAR  (F6)", "btn_start": "ACTIVAR  (F6)",
        "energy": "Vigila tu energía de profesión en el menú de profesiones (K por defecto). Con 0 de energía tu personaje no pescará.",
        "ontop": "Siempre visible",
        "footer": "Colócate junto al agua y haz clic en la ventana del juego.   F6 = activar / desactivar   F9 = captura de diagnóstico",
        "no_game": "No se encuentra el juego: inicia Misa Online.",
        "wait_focus": "Esperando a que hagas clic en la ventana del juego.",
        "no_dump": "No se encuentra la ventana del juego: no se puede hacer la captura.",
        "dump": "Guardado {file} - barra detectada: {yn}", "yes": "SÍ", "no": "NO",
        "cfg_err": "Error en config.ini:", "err": "MisaAutoFishing - error",
    },
    "fr": {
        "on": "PÊCHE AUTOMATIQUE ACTIVÉE", "on_sub": "Appuie sur F6 pour la désactiver",
        "on_game": "Le jeu doit être lancé et sa fenêtre active, sinon la pêche se met en pause.",
        "off": "PÊCHE AUTOMATIQUE DÉSACTIVÉE", "off_sub": "Appuie sur F6 pour activer la pêche automatique",
        "btn_stop": "DÉSACTIVER  (F6)", "btn_start": "ACTIVER  (F6)",
        "energy": "Surveille ton énergie de métier dans le menu des métiers (K par défaut). À 0 d'énergie, ton personnage ne pêchera pas.",
        "ontop": "Toujours au premier plan",
        "footer": "Place-toi au bord de l'eau et clique dans la fenêtre du jeu.   F6 = activer / désactiver   F9 = capture de diagnostic",
        "no_game": "Jeu introuvable - lance Misa Online.",
        "wait_focus": "En attente d'un clic dans la fenêtre du jeu.",
        "no_dump": "Fenêtre du jeu introuvable - capture impossible.",
        "dump": "Enregistré : {file} - barre détectée : {yn}", "yes": "OUI", "no": "NON",
        "cfg_err": "Erreur dans config.ini :", "err": "MisaAutoFishing - erreur",
    },
    "ko": {
        "on": "자동 낚시가 켜져 있습니다", "on_sub": "끄려면 F6을 누르세요",
        "on_game": "게임이 실행 중이고 게임 창이 활성화되어 있어야 합니다. 그렇지 않으면 낚시가 멈춥니다.",
        "off": "자동 낚시가 꺼져 있습니다", "off_sub": "자동 낚시를 켜려면 F6을 누르세요",
        "btn_stop": "끄기  (F6)", "btn_start": "켜기  (F6)",
        "energy": "직업 메뉴(기본 키 K)에서 직업 에너지를 꼭 확인하세요. 에너지가 0이면 낚시를 할 수 없습니다.",
        "ontop": "항상 위에 표시",
        "footer": "물가에 서서 게임 창을 클릭하세요.   F6 = 켜기 / 끄기   F9 = 진단 스크린샷",
        "no_game": "게임을 찾을 수 없습니다 - Misa Online을 실행하세요.",
        "wait_focus": "게임 창을 클릭하기를 기다리는 중입니다.",
        "no_dump": "게임 창을 찾을 수 없어 스크린샷을 저장할 수 없습니다.",
        "dump": "저장됨: {file} - 게이지 감지: {yn}", "yes": "예", "no": "아니요",
        "cfg_err": "config.ini 오류:", "err": "MisaAutoFishing - 오류",
    },
    "pt": {
        "on": "PESCA AUTOMÁTICA LIGADA", "on_sub": "Pressione F6 para desligar",
        "on_game": "O jogo precisa estar aberto e com a janela ativa - caso contrário, a pesca pausa.",
        "off": "PESCA AUTOMÁTICA DESLIGADA", "off_sub": "Pressione F6 para ligar a pesca automática",
        "btn_stop": "DESLIGAR  (F6)", "btn_start": "LIGAR  (F6)",
        "energy": "Fique de olho na energia de profissão no menu de profissões (K por padrão). Com 0 de energia, seu personagem não vai pescar.",
        "ontop": "Sempre no topo",
        "footer": "Fique perto da água e clique na janela do jogo.   F6 = ligar / desligar   F9 = captura de diagnóstico",
        "no_game": "Jogo não encontrado - abra o Misa Online.",
        "wait_focus": "Aguardando você clicar na janela do jogo.",
        "no_dump": "Janela do jogo não encontrada - não é possível capturar.",
        "dump": "Salvo: {file} - barra detectada: {yn}", "yes": "SIM", "no": "NÃO",
        "cfg_err": "Erro no config.ini:", "err": "MisaAutoFishing - erro",
    },
    "ro": {
        "on": "PESCUITUL AUTOMAT ESTE PORNIT", "on_sub": "Apasă F6 pentru a-l opri",
        "on_game": "Jocul trebuie să fie pornit și fereastra lui activă - altfel pescuitul se oprește.",
        "off": "PESCUITUL AUTOMAT ESTE OPRIT", "off_sub": "Apasă F6 pentru a porni pescuitul automat",
        "btn_stop": "OPREȘTE  (F6)", "btn_start": "PORNEȘTE  (F6)",
        "energy": "Verifică energia profesiei în meniul profesiilor (implicit K). La 0 energie, personajul nu va pescui.",
        "ontop": "Mereu deasupra",
        "footer": "Stai lângă apă și dă clic în fereastra jocului.   F6 = pornit / oprit   F9 = captură de diagnostic",
        "no_game": "Jocul nu a fost găsit - pornește Misa Online.",
        "wait_focus": "Aștept să dai clic în fereastra jocului.",
        "no_dump": "Fereastra jocului nu a fost găsită - nu pot face captura.",
        "dump": "Salvat: {file} - bară detectată: {yn}", "yes": "DA", "no": "NU",
        "cfg_err": "Eroare în config.ini:", "err": "MisaAutoFishing - eroare",
    },
    "ru": {
        "on": "АВТОРЫБАЛКА ВКЛЮЧЕНА", "on_sub": "Чтобы выключить, нажмите F6",
        "on_game": "Игра должна быть запущена, а её окно активно - иначе рыбалка встанет на паузу.",
        "off": "АВТОРЫБАЛКА ВЫКЛЮЧЕНА", "off_sub": "Чтобы включить авторыбалку, нажмите F6",
        "btn_stop": "ВЫКЛЮЧИТЬ  (F6)", "btn_start": "ВКЛЮЧИТЬ  (F6)",
        "energy": "Следите за энергией профессии в меню профессий (по умолчанию K). При 0 энергии персонаж не сможет рыбачить.",
        "ontop": "Поверх всех окон",
        "footer": "Встаньте у воды и кликните по окну игры.   F6 = вкл / выкл   F9 = диагностический скриншот",
        "no_game": "Игра не найдена - запустите Misa Online.",
        "wait_focus": "Жду, пока вы кликнете по окну игры.",
        "no_dump": "Окно игры не найдено - скриншот невозможен.",
        "dump": "Сохранено: {file} - шкала найдена: {yn}", "yes": "ДА", "no": "НЕТ",
        "cfg_err": "Ошибка в config.ini:", "err": "MisaAutoFishing - ошибка",
    },
    "tr": {
        "on": "OTOMATİK BALIK TUTMA AÇIK", "on_sub": "Kapatmak için F6'ya bas",
        "on_game": "Oyun açık ve penceresi etkin olmalı - aksi halde balık tutma duraklar.",
        "off": "OTOMATİK BALIK TUTMA KAPALI", "off_sub": "Otomatik balık tutmayı açmak için F6'ya bas",
        "btn_stop": "KAPAT  (F6)", "btn_start": "AÇ  (F6)",
        "energy": "Meslek enerjini meslek menüsünden kontrol et (varsayılan K). Enerji 0 olursa karakterin balık tutamaz.",
        "ontop": "Her zaman üstte",
        "footer": "Suyun kenarında dur ve oyun penceresine tıkla.   F6 = aç / kapat   F9 = tanılama ekran görüntüsü",
        "no_game": "Oyun bulunamadı - Misa Online'ı başlat.",
        "wait_focus": "Oyun penceresine tıklamanı bekliyorum.",
        "no_dump": "Oyun penceresi bulunamadı - ekran görüntüsü alınamıyor.",
        "dump": "Kaydedildi: {file} - çubuk algılandı: {yn}", "yes": "EVET", "no": "HAYIR",
        "cfg_err": "config.ini dosyasında hata:", "err": "MisaAutoFishing - hata",
    },
    "zh": {
        "on": "自動釣魚已開啟", "on_sub": "按 F6 關閉",
        "on_game": "遊戲必須保持開啟且視窗為作用中，否則釣魚會暫停。",
        "off": "自動釣魚已關閉", "off_sub": "按 F6 開啟自動釣魚",
        "btn_stop": "關閉  (F6)", "btn_start": "開啟  (F6)",
        "energy": "請在專業選單（預設為 K）中留意專業能量。能量為 0 時，角色將無法釣魚。",
        "ontop": "視窗置頂",
        "footer": "站在水邊並點擊遊戲視窗。   F6 = 開啟 / 關閉   F9 = 診斷截圖",
        "no_game": "找不到遊戲 - 請啟動 Misa Online。",
        "wait_focus": "等待你點擊遊戲視窗。",
        "no_dump": "找不到遊戲視窗 - 無法截圖。",
        "dump": "已儲存：{file} - 偵測到量條：{yn}", "yes": "是", "no": "否",
        "cfg_err": "config.ini 發生錯誤：", "err": "MisaAutoFishing - 錯誤",
    },
}


def lang_font(code):
    """Segoe UI nie ma znakow koreanskich i chinskich - dla nich osobne fonty Windows."""
    if IS_WIN:
        return {"ko": "Malgun Gothic", "zh": "Microsoft JhengHei UI"}.get(code, "Segoe UI")
    return "DejaVu Sans"


# ------------------------------------------------------------------------- GUI

BG = "#14161b"
CARD_OFF, CARD_ON = "#b83227", "#1e8f4e"
BTN_OFF, BTN_ON = "#23a55a", "#c0392b"
FG, MUTED, YELLOW = "#ffffff", "#8b93a1", "#f5c542"
GOLD, PANEL = "#e2b65c", "#1d2027"
WARN_BG, WARN_FG = "#3a2f12", "#ffd166"
DISCORD = "#5865F2"


def pick_language(root):
    """Okno wyboru jezyka przy kazdym starcie. Zwraca kod jezyka albo None."""
    import tkinter as tk
    chosen = {"code": None}
    font = lang_font("en")
    frame = tk.Frame(root, bg=BG, padx=24, pady=20)
    frame.pack()
    tk.Label(frame, text="MisaAutoFishing", font=(font, 20, "bold"), fg=FG, bg=BG).pack()
    tk.Label(frame, text="Wybierz język  ·  Choose language", font=(font, 11), fg=MUTED, bg=BG).pack(pady=(2, 14))
    box = tk.Frame(frame, bg=PANEL, padx=6, pady=6, highlightthickness=1, highlightbackground="#5a4a2a")
    box.pack()

    def choose(code):
        chosen["code"] = code
        frame.destroy()
        root.quit()

    for code, name in LANGS:
        b = tk.Button(box, text=name, font=(lang_font(code), 13), width=22, anchor="w", padx=14, pady=4,
                      relief="flat", bd=0, highlightthickness=0, cursor="hand2", bg=PANEL, activebackground="#2c313b",
                      fg=GOLD if code == "pl" else "#e8e2d6", activeforeground=FG,
                      command=lambda c=code: choose(c))
        b.pack(fill="x")
        b.bind("<Enter>", lambda e, w=b: w.config(bg="#2c313b"))
        b.bind("<Leave>", lambda e, w=b: w.config(bg=PANEL))
    root.title("MisaAutoFishing")
    root.protocol("WM_DELETE_WINDOW", root.quit)
    try:
        root.eval("tk::PlaceWindow . center")
    except Exception:
        pass
    root.mainloop()
    return chosen["code"]


class App:
    def __init__(self, root, bot, lang):
        import tkinter as tk
        self.tk = tk
        self.root, self.bot, self.lang = root, bot, lang
        self.t = T[lang]
        self.shown = None
        self.shown_note = object()
        self.after_id = None
        F = lang_font(lang)

        root.title("MisaAutoFishing by JustPLGuy")
        root.configure(bg=BG)
        root.resizable(False, False)
        root.minsize(540, 0)

        # --- rozwijana lista jezykow (prawy gorny rog)
        top = tk.Frame(root, bg=BG)
        top.pack(fill="x", padx=16, pady=(12, 0))
        names = [n for _, n in LANGS]
        self.lang_var = tk.StringVar(value=dict(LANGS)[lang])
        om = tk.OptionMenu(top, self.lang_var, *names, command=self.change_lang)
        om.config(font=(F, 10), bg=PANEL, fg=FG, activebackground="#2c313b", activeforeground=FG,
                  relief="flat", bd=0, highlightthickness=1, highlightbackground="#5a4a2a",
                  cursor="hand2", width=12, anchor="w", padx=8)
        menu = om["menu"]
        menu.config(bg=PANEL, fg="#e8e2d6", activebackground="#2c313b", activeforeground=FG,
                    font=(lang_font("en"), 10), bd=0)
        for i, (code, _) in enumerate(LANGS):
            menu.entryconfig(i, font=(lang_font(code), 10), foreground=GOLD if code == lang else "#e8e2d6")
        om.pack(side="right")

        self.card = tk.Frame(root, padx=24, pady=26)
        self.card.pack(fill="x", padx=16, pady=(8, 12))
        self.big = tk.Label(self.card, font=(F, 20, "bold"), fg=FG, wraplength=470, justify="center")
        self.big.pack()
        self.small = tk.Label(self.card, font=(F, 12), fg=FG, wraplength=470, justify="center")
        self.small.pack(pady=(10, 0))
        self.game = tk.Label(self.card, font=(F, 10, "bold"), fg="#d9ffe6", wraplength=470, justify="center")

        self.btn = tk.Button(root, font=(F, 13, "bold"), fg=FG, activeforeground=FG,
                             relief="flat", bd=0, highlightthickness=0, cursor="hand2", pady=10, command=bot.toggle)
        self.btn.pack(fill="x", padx=16)

        warn = tk.Frame(root, bg=WARN_BG, padx=12, pady=9)
        warn.pack(fill="x", padx=16, pady=(12, 0))
        tk.Label(warn, text="!", font=(F, 16, "bold"), fg=WARN_BG, bg=WARN_FG, width=2).pack(side="left", padx=(0, 10))
        tk.Label(warn, text=self.t["energy"], font=(F, 10, "bold"), fg=WARN_FG, bg=WARN_BG,
                 wraplength=440, justify="left", anchor="w").pack(side="left", fill="x")

        self.note = tk.Label(root, font=(F, 10, "bold"), fg=YELLOW, bg=BG,
                             wraplength=500, justify="left", anchor="w")
        self.note.pack(fill="x", padx=16, pady=(10, 0))

        if lang == "pl":
            import webbrowser
            dc = tk.Label(root, text="  " + self.t["discord"] + "  →", font=(F, 11, "bold"),
                          fg=FG, bg=DISCORD, pady=8, cursor="hand2")
            dc.pack(fill="x", padx=16, pady=(8, 0))
            dc.bind("<Button-1>", lambda e: webbrowser.open(DISCORD_PL))
            dc.bind("<Enter>", lambda e: dc.config(bg="#4752c4"))
            dc.bind("<Leave>", lambda e: dc.config(bg=DISCORD))

        self.ontop = tk.BooleanVar(value=True)
        tk.Checkbutton(root, text=self.t["ontop"], variable=self.ontop, command=self.apply_top,
                       bg=BG, fg=MUTED, selectcolor="#23262e", activebackground=BG,
                       activeforeground=FG, font=(F, 9), bd=0, highlightthickness=0
                       ).pack(anchor="w", padx=12, pady=(8, 0))
        tk.Label(root, text=self.t["footer"], fg=MUTED, bg=BG, font=(F, 9),
                 wraplength=510, justify="left").pack(anchor="w", padx=16, pady=(2, 14))

        self.apply_top()
        root.protocol("WM_DELETE_WINDOW", self.close)
        self.tick()

    def change_lang(self, name):
        code = {n: c for c, n in LANGS}[name]
        if code == self.lang:
            return
        if self.after_id:
            self.root.after_cancel(self.after_id)
        for w in self.root.winfo_children():
            w.destroy()
        write_cfg(code)  # komentarze w config.ini w nowym jezyku
        App(self.root, self.bot, code)

    def apply_top(self):
        self.root.attributes("-topmost", bool(self.ontop.get()))

    def paint(self, active):
        t = self.t
        if active:
            card, big, small, btn, btxt = CARD_ON, t["on"], t["on_sub"], BTN_ON, t["btn_stop"]
        else:
            card, big, small, btn, btxt = CARD_OFF, t["off"], t["off_sub"], BTN_OFF, t["btn_start"]
        self.card.config(bg=card)
        self.big.config(text=big, bg=card)
        self.small.config(text=small, bg=card)
        if active:
            self.game.config(text=t["on_game"], bg=card)
            self.game.pack(pady=(8, 0))
        else:
            self.game.pack_forget()
        self.btn.config(text=btxt, bg=btn, activebackground=btn)

    def note_text(self, note):
        if not note:
            return ""
        key, params = note
        if key == "dump":
            params = dict(params, yn=self.t["yes"] if params.get("ok") else self.t["no"])
        return self.t[key].format(**params)

    def tick(self):
        if self.bot.error:
            from tkinter import messagebox
            messagebox.showerror(self.t["err"], self.bot.error)
            self.root.destroy()
            return
        if self.bot.active != self.shown:
            self.shown = self.bot.active
            self.paint(self.shown)
        note = self.bot.note
        if note != self.shown_note:
            self.shown_note = note
            self.note.config(text=self.note_text(note))
        self.after_id = self.root.after(100, self.tick)

    def close(self):
        self.bot.stop = True
        self.bot.join(timeout=1.0)
        self.root.destroy()


def main():
    import tkinter as tk
    from tkinter import messagebox
    if not IS_WIN:
        print("Ten program działa tylko na Windows.")
        return
    root = tk.Tk()
    root.configure(bg=BG)
    root.resizable(False, False)
    saved = read_cfg_values().get("language", "").strip().lower()
    lang = saved if saved in T else pick_language(root)
    if not lang:
        root.destroy()
        return
    try:
        cfg = load_cfg(lang)
    except Exception as e:
        messagebox.showerror(T[lang]["err"], f"{T[lang]['cfg_err']}\n{e}")
        root.destroy()
        return
    bot = Bot(cfg)
    bot.start()
    App(root, bot, lang)
    root.mainloop()


if __name__ == "__main__":
    main()
