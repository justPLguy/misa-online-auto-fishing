# MisaAutoFishing

Automatic fishing for **Misa Online** — by JustPLGuy.

**English** · [Deutsch](#other-languages) · [Español](#other-languages) · [Français](#other-languages) · [한국어](#other-languages) · [Polski](#other-languages) · [Português](#other-languages) · [Română](#other-languages) · [русский](#other-languages) · [Türkçe](#other-languages) · [繁體中文](#other-languages)

Stand by the water, press **F6**, and MisaAutoFishing casts the rod, waits for a bite and presses **G** when the needle is inside the green zone. Then it casts again — over and over.

## Features

- Simple window with a big ON / OFF panel (green / red) and a start/stop button
- **F6** toggles auto fishing — works from inside the game
- 11 languages, same as the game: Deutsch, English, Español, Français, 한국어, Polski, Português, Română, русский, Türkçe, 繁體中文 — chosen on the first start, remembered, and switchable any time from the dropdown
- "Always on top" option for windowed mode
- Presses keys **only when the game window is active** — click anywhere else and it pauses by itself
- Screen-reading only: it does not read game memory and does not modify any game files

## Usage

1. Download `MisaAutoFishing.exe` from [Releases](../../releases).
2. Start Misa Online (windowed or borderless window recommended) and stand by the water.
3. Run `MisaAutoFishing.exe` and pick your language on the first start — it is remembered for next time (you can switch it any time from the dropdown). It asks for administrator rights — this is needed so the key presses reach the game.
4. Press **TURN ON** (or **F6**) and click into the game window.

> ⚠️ **Profession energy:** keep an eye on your profession energy in the profession menu (**K** by default). At 0 energy your character can't fish.
>
> The game must stay running and its window must be active while auto fishing is on.

| Key | Action |
|-----|--------|
| F6  | Turn auto fishing on / off |
| F9  | Save a diagnostic screenshot (`debug_*.png`) next to the EXE |

## Settings

`config.ini` is created next to the EXE on first launch. You can change timings (wait after cast, wait after catch, reaction delay) and detection colors there. Restart the program after editing.

Setting names are the same in every language (e.g. `reaction_delay_ms`); the comments inside the file follow the language selected in the program.

## Troubleshooting

- **Bar not detected / presses at the wrong moment** — while the fishing bar is on screen press **F9** and attach the two `debug_*.png` files to an issue.
- **Pressing too early or too late** — adjust `reaction_delay_ms` (reaction delay in ms) in `config.ini`.
- **G does nothing in game** — make sure the program runs as administrator and the game window is focused.

## Building from source

Requirements: Windows 10/11 and [Python 3.10+](https://www.python.org/downloads/) (tick **"Add python.exe to PATH"** during installation).

Double-click **`BUILD_EXE.bat`** — it installs the dependencies from `requirements.txt` plus PyInstaller and builds `MisaAutoFishing.exe` in the same folder.

Or manually:

```bat
pip install -r requirements.txt pyinstaller
pyinstaller --onefile --windowed --uac-admin --name MisaAutoFishing misa_auto_fishing.py
```

## Disclaimer

Fan-made tool, not affiliated with the developers of Misa Online. Automating gameplay may be against the game's rules — use at your own risk.

## Other languages

<details>
<summary><b>Deutsch</b></summary>

#### WAS ES MACHT
Das Programm wirft die Angel aus (G), wartet auf einen Biss und drückt G, wenn die Nadel im grünen Bereich ist. Danach wirft es erneut aus - immer wieder.

Es arbeitet nur mit dem Bildschirminhalt: Es liest keinen Spielspeicher und verändert keine Spieldateien.

#### BENUTZUNG
1. Starte Misa Online (am besten im Fenster- oder randlosen Fenstermodus) und stell dich ans Wasser.
2. Starte `MisaAutoFishing.exe`. Beim ersten Start wählst du deine Sprache - das Programm merkt sie sich (ändern kannst du sie jederzeit über die Auswahlliste oben rechts). Das Programm fragt nach Administratorrechten - diese sind nötig, damit die Tastendrücke im Spiel ankommen.
3. Klicke auf EINSCHALTEN (oder drücke F6) und klicke danach ins Spielfenster.
4. Zum Stoppen: F6 oder die Schaltfläche AUSSCHALTEN. Schließen des Fensters beendet das Programm.

#### TASTEN
- **F6** – automatisches Angeln an / aus (funktioniert auch im Spiel)
- **F9** – Diagnose-Screenshot (Dateien `debug_*.png` neben dem Programm)

#### WICHTIG
- Behalte deine Berufsenergie im Berufsmenü im Blick (standardmäßig K). Bei 0 Energie kann deine Figur nicht angeln.
- Während des automatischen Angelns muss das Spiel laufen und sein Fenster aktiv sein. Klickst du in ein anderes Fenster, pausiert das Programm von selbst.
- Die Sprache kannst du jederzeit über die Auswahlliste oben rechts ändern.
- Die Option "Immer im Vordergrund" hält das Programmfenster über dem Spiel.

#### EINSTELLUNGEN
Beim ersten Start wird neben dem Programm die Datei `config.ini` erstellt. Dort kannst du Wartezeiten und die Reaktionsverzögerung (`reaction_delay_ms`) ändern. Starte das Programm danach neu.

#### PROBLEMLÖSUNG
- Die Leiste wird nicht erkannt oder G wird im falschen Moment gedrückt: Drücke F9, während die Leiste sichtbar ist, und hänge die Dateien `debug_*.png` an ein Issue auf GitHub an.
- Drückt etwas zu früh oder zu spät: Passe `reaction_delay_ms` in der `config.ini` an.
- G bewirkt im Spiel nichts: Starte das Programm als Administrator und achte darauf, dass das Spielfenster aktiv ist.

#### HINWEIS
Fan-Projekt, nicht mit den Entwicklern von Misa Online verbunden. Das Automatisieren des Spiels kann gegen die Spielregeln verstoßen - Nutzung auf eigenes Risiko.

</details>

<details>
<summary><b>Español</b></summary>

#### QUÉ HACE
El programa lanza la caña (G), espera a que pique y pulsa G cuando la aguja está dentro de la zona verde. Después vuelve a lanzar, una y otra vez.

Funciona solo leyendo la pantalla: no lee la memoria del juego ni modifica ningún archivo del juego.

#### CÓMO USARLO
1. Inicia Misa Online (mejor en modo ventana o ventana sin bordes) y colócate junto al agua.
2. Ejecuta `MisaAutoFishing.exe`. La primera vez elige tu idioma: el programa lo recuerda (puedes cambiarlo cuando quieras en la lista desplegable de arriba a la derecha). Pedirá permisos de administrador; son necesarios para que las pulsaciones lleguen al juego.
3. Haz clic en ACTIVAR (o pulsa F6) y después haz clic en la ventana del juego.
4. Para detenerlo: F6 o el botón DESACTIVAR. Al cerrar la ventana se cierra el programa.

#### TECLAS
- **F6** – activar / desactivar la pesca automática (también funciona dentro del juego)
- **F9** – captura de diagnóstico (archivos `debug_*.png` junto al programa)

#### IMPORTANTE
- Vigila tu energía de profesión en el menú de profesiones (K por defecto). Con 0 de energía tu personaje no pescará.
- Mientras la pesca automática está activada, el juego debe estar abierto y su ventana activa. Si haces clic en otra ventana, el programa se pausa solo.
- Puedes cambiar el idioma en cualquier momento desde la lista desplegable de la esquina superior derecha.
- La opción "Siempre visible" mantiene la ventana del programa por encima del juego.

#### AJUSTES
En el primer inicio se crea el archivo `config.ini` junto al programa. Allí puedes cambiar los tiempos de espera y el retraso de reacción (`reaction_delay_ms`). Reinicia el programa después de editarlo.

#### PROBLEMAS
- No detecta la barra o pulsa G en el momento equivocado: con la barra en pantalla pulsa F9 y adjunta los archivos `debug_*.png` a un issue en GitHub.
- Pulsa un poco antes o después de tiempo: ajusta `reaction_delay_ms` en `config.ini`.
- G no hace nada en el juego: ejecuta el programa como administrador y asegúrate de que la ventana del juego esté activa.

#### AVISO
Herramienta hecha por fans, sin relación con los desarrolladores de Misa Online. Automatizar el juego puede ir contra sus normas; úsala bajo tu propia responsabilidad.

</details>

<details>
<summary><b>Français</b></summary>

#### CE QUE ÇA FAIT
Le programme lance la canne (G), attend une touche et appuie sur G quand l'aiguille est dans la zone verte. Puis il relance, encore et encore.

Il fonctionne uniquement en lisant l'écran : il ne lit pas la mémoire du jeu et ne modifie aucun fichier du jeu.

#### UTILISATION
1. Lance Misa Online (de préférence en mode fenêtré ou fenêtré sans bordure) et place-toi au bord de l'eau.
2. Lance `MisaAutoFishing.exe`. Au premier démarrage, choisis ta langue : le programme la retient (tu peux la changer à tout moment dans la liste déroulante en haut à droite). Le programme demande les droits administrateur : ils sont nécessaires pour que les touches arrivent au jeu.
3. Clique sur ACTIVER (ou appuie sur F6), puis clique dans la fenêtre du jeu.
4. Pour arrêter : F6 ou le bouton DÉSACTIVER. Fermer la fenêtre quitte le programme.

#### TOUCHES
- **F6** – activer / désactiver la pêche automatique (fonctionne aussi en jeu)
- **F9** – capture de diagnostic (fichiers `debug_*.png` à côté du programme)

#### IMPORTANT
- Surveille ton énergie de métier dans le menu des métiers (K par défaut). À 0 d'énergie, ton personnage ne pêchera pas.
- Pendant la pêche automatique, le jeu doit être lancé et sa fenêtre active. Si tu cliques dans une autre fenêtre, le programme se met en pause tout seul.
- Tu peux changer de langue à tout moment avec la liste déroulante en haut à droite.
- L'option « Toujours au premier plan » garde la fenêtre du programme au-dessus du jeu.

#### PARAMÈTRES
Au premier lancement, un fichier `config.ini` est créé à côté du programme. Tu peux y modifier les temps d'attente et le délai de réaction (`reaction_delay_ms`). Redémarre le programme après modification.

#### PROBLÈMES
- La barre n'est pas détectée ou G est pressé au mauvais moment : quand la barre est à l'écran, appuie sur F9 et joins les fichiers `debug_*.png` à une issue sur GitHub.
- Appuie un peu trop tôt ou trop tard : ajuste `reaction_delay_ms` dans `config.ini`.
- G ne fait rien en jeu : lance le programme en tant qu'administrateur et vérifie que la fenêtre du jeu est active.

#### AVERTISSEMENT
Outil créé par un fan, sans lien avec les développeurs de Misa Online. Automatiser le jeu peut être contraire à ses règles - utilisation à tes risques et périls.

</details>

<details>
<summary><b>한국어</b></summary>

#### 기능
프로그램이 낚싯대를 던지고(G), 입질을 기다린 뒤 바늘이 초록색 구간에 들어오면 G를 누릅니다. 그런 다음 다시 낚싯대를 던지며 이를 계속 반복합니다.

화면만 읽어서 동작합니다. 게임 메모리를 읽지 않으며 게임 파일도 변경하지 않습니다.

#### 사용 방법
1. Misa Online을 실행하고(창 모드 또는 테두리 없는 창 모드 권장) 캐릭터를 물가에 세웁니다.
2. `MisaAutoFishing.exe`를 실행합니다. 처음 실행할 때 언어를 선택하면 프로그램이 기억합니다(오른쪽 위 드롭다운에서 언제든지 바꿀 수 있습니다). 관리자 권한을 요청하는데, 키 입력이 게임에 전달되려면 필요합니다.
3. 켜기 버튼을 클릭하거나 F6을 누른 다음 게임 창을 클릭합니다.
4. 멈추려면 F6 또는 끄기 버튼을 누르세요. 창을 닫으면 프로그램이 종료됩니다.

#### 단축키
- **F6** – 자동 낚시 켜기 / 끄기 (게임 안에서도 작동)
- **F9** – 진단 스크린샷 (프로그램 옆에 `debug_*.png` 파일 저장)

#### 중요
- 직업 메뉴(기본 키 K)에서 직업 에너지를 꼭 확인하세요. 에너지가 0이면 낚시를 할 수 없습니다.
- 자동 낚시 중에는 게임이 실행 중이고 게임 창이 활성화되어 있어야 합니다. 다른 창을 클릭하면 프로그램이 자동으로 일시 정지됩니다.
- 오른쪽 위의 드롭다운 목록에서 언제든지 언어를 바꿀 수 있습니다.
- "항상 위에 표시" 옵션을 켜면 프로그램 창이 게임 위에 표시됩니다.

#### 설정
처음 실행하면 프로그램 옆에 `config.ini` 파일이 만들어집니다. 여기서 대기 시간과 반응 지연(`reaction_delay_ms`)을 바꿀 수 있습니다. 수정한 뒤에는 프로그램을 다시 실행하세요.

#### 문제 해결
- 게이지를 감지하지 못하거나 엉뚱한 순간에 G를 누르는 경우: 게이지가 화면에 있을 때 F9를 누르고 `debug_*.png` 파일을 GitHub 이슈에 첨부해 주세요.
- 조금 일찍 또는 늦게 누르는 경우: `config.ini`에서 `reaction_delay_ms` 값을 조정하세요.
- 게임에서 G가 작동하지 않는 경우: 프로그램을 관리자 권한으로 실행하고 게임 창이 활성화되어 있는지 확인하세요.

#### 알림
팬이 만든 도구이며 Misa Online 개발사와 관련이 없습니다. 게임 플레이 자동화는 게임 규정에 어긋날 수 있으니 본인 책임하에 사용하세요.

</details>

<details>
<summary><b>Polski</b></summary>

#### CO ROBI
Program sam zarzuca wędkę (G), czeka na branie i wciska G, gdy igła jest w zielonym polu. Potem zarzuca ponownie - i tak w kółko.

Działa wyłącznie na podstawie obrazu z ekranu: nie czyta pamięci gry i nie zmienia żadnych plików gry.

#### JAK UŻYWAĆ
1. Uruchom Misa Online (najlepiej w oknie lub w oknie bez ramek) i stań postacią nad wodą.
2. Uruchom `MisaAutoFishing.exe`. Przy pierwszym uruchomieniu wybierz język - program go zapamięta (zmienisz go w każdej chwili na liście w prawym górnym rogu). Program poprosi o uprawnienia administratora - są potrzebne, żeby wciśnięcia klawisza docierały do gry.
3. Kliknij WŁĄCZ (albo wciśnij F6), a potem kliknij w okno gry.
4. Aby wyłączyć: F6 albo przycisk WYŁĄCZ. Zamknięcie okna kończy program.

#### KLAWISZE
- **F6** – włącz / wyłącz automatyczny połów (działa też w grze)
- **F9** – zrzut diagnostyczny (pliki `debug_*.png` obok programu)

#### WAŻNE
- Sprawdzaj energię profesji w menu profesji (domyślnie K). Przy 0 energii postać nie będzie łowić ryb.
- Podczas połowu gra musi być włączona, a jej okno aktywne. Gdy klikniesz w inne okno, program sam się wstrzyma.
- Język zmienisz w każdej chwili w rozwijanej liście w prawym górnym rogu.
- Opcja "Zawsze na wierzchu" trzyma okno programu nad grą.

#### USTAWIENIA
Przy pierwszym uruchomieniu obok programu tworzy się plik `config.ini`. Możesz w nim zmienić czasy oczekiwania i opóźnienie reakcji (`reaction_delay_ms`). Po zmianie uruchom program ponownie.

#### PROBLEMY
- Program nie wykrywa paska albo wciska G w złym momencie: gdy pasek jest na ekranie, wciśnij F9 i dołącz pliki `debug_*.png` do zgłoszenia na GitHubie.
- Wciska trochę za wcześnie lub za późno: zmień `reaction_delay_ms` w `config.ini`.
- G nic nie robi w grze: uruchom program jako administrator i upewnij się, że okno gry jest aktywne.

#### UWAGA
Narzędzie fanowskie, niezwiązane z twórcami Misa Online. Automatyzacja rozgrywki może być niezgodna z regulaminem gry - używasz na własne ryzyko.

</details>

<details>
<summary><b>Português</b></summary>

#### O QUE FAZ
O programa lança a vara (G), espera o peixe fisgar e pressiona G quando a agulha está dentro da área verde. Depois lança de novo, sem parar.

Funciona apenas lendo a tela: não lê a memória do jogo e não altera nenhum arquivo do jogo.

#### COMO USAR
1. Abra o Misa Online (de preferência em modo janela ou janela sem bordas) e fique perto da água.
2. Execute o `MisaAutoFishing.exe`. Na primeira vez, escolha o idioma - o programa se lembra dele (você pode trocá-lo a qualquer momento na lista suspensa no canto superior direito). O programa pede permissão de administrador - ela é necessária para que as teclas cheguem ao jogo.
3. Clique em LIGAR (ou pressione F6) e depois clique na janela do jogo.
4. Para parar: F6 ou o botão DESLIGAR. Fechar a janela encerra o programa.

#### TECLAS
- **F6** – ligar / desligar a pesca automática (funciona também dentro do jogo)
- **F9** – captura de diagnóstico (arquivos `debug_*.png` ao lado do programa)

#### IMPORTANTE
- Fique de olho na energia de profissão no menu de profissões (K por padrão). Com 0 de energia, seu personagem não vai pescar.
- Durante a pesca automática, o jogo precisa estar aberto e com a janela ativa. Se você clicar em outra janela, o programa pausa sozinho.
- Você pode trocar o idioma a qualquer momento na lista suspensa no canto superior direito.
- A opção "Sempre no topo" mantém a janela do programa acima do jogo.

#### CONFIGURAÇÕES
Na primeira execução, o arquivo `config.ini` é criado ao lado do programa. Nele você pode alterar os tempos de espera e o atraso de reação (`reaction_delay_ms`). Reinicie o programa depois de editar.

#### PROBLEMAS
- A barra não é detectada ou o G é pressionado na hora errada: com a barra na tela, pressione F9 e anexe os arquivos `debug_*.png` a uma issue no GitHub.
- Pressiona um pouco cedo ou tarde demais: ajuste `reaction_delay_ms` no `config.ini`.
- O G não faz nada no jogo: execute o programa como administrador e verifique se a janela do jogo está ativa.

#### AVISO
Ferramenta feita por fã, sem ligação com os desenvolvedores do Misa Online. Automatizar o jogo pode violar as regras do jogo - use por sua conta e risco.

</details>

<details>
<summary><b>Română</b></summary>

#### CE FACE
Programul aruncă undița (G), așteaptă să muște peștele și apasă G când acul este în zona verde. Apoi aruncă din nou - la nesfârșit.

Funcționează doar citind ecranul: nu citește memoria jocului și nu modifică niciun fișier al jocului.

#### CUM SE FOLOSEȘTE
1. Pornește Misa Online (de preferat în fereastră sau fereastră fără margini) și stai lângă apă.
2. Pornește `MisaAutoFishing.exe`. La prima pornire alege limba - programul o reține (o poți schimba oricând din lista derulantă din dreapta sus). Programul cere drepturi de administrator - sunt necesare ca apăsările de taste să ajungă în joc.
3. Apasă butonul PORNEȘTE (sau F6), apoi dă clic în fereastra jocului.
4. Pentru oprire: F6 sau butonul OPREȘTE. Închiderea ferestrei închide programul.

#### TASTE
- **F6** – pornește / oprește pescuitul automat (funcționează și în joc)
- **F9** – captură de diagnostic (fișiere `debug_*.png` lângă program)

#### IMPORTANT
- Verifică energia profesiei în meniul profesiilor (implicit K). La 0 energie, personajul nu va pescui.
- Cât timp pescuitul automat este pornit, jocul trebuie să fie pornit și fereastra lui activă. Dacă dai clic în altă fereastră, programul se oprește singur temporar.
- Poți schimba limba oricând din lista derulantă din colțul din dreapta sus.
- Opțiunea „Mereu deasupra” ține fereastra programului deasupra jocului.

#### SETĂRI
La prima pornire se creează fișierul `config.ini` lângă program. Acolo poți schimba timpii de așteptare și întârzierea de reacție (`reaction_delay_ms`). Repornește programul după modificare.

#### PROBLEME
- Bara nu este detectată sau G este apăsat la momentul greșit: cât timp bara este pe ecran, apasă F9 și atașează fișierele `debug_*.png` la un issue pe GitHub.
- Apasă puțin prea devreme sau prea târziu: modifică `reaction_delay_ms` în `config.ini`.
- G nu face nimic în joc: pornește programul ca administrator și asigură-te că fereastra jocului este activă.

#### AVERTISMENT
Unealtă făcută de un fan, fără legătură cu dezvoltatorii Misa Online. Automatizarea jocului poate încălca regulile jocului - o folosești pe propria răspundere.

</details>

<details>
<summary><b>русский</b></summary>

#### ЧТО ДЕЛАЕТ
Программа забрасывает удочку (G), ждёт поклёвку и нажимает G, когда стрелка находится в зелёной зоне. Затем снова забрасывает - и так по кругу.

Работает только по изображению на экране: не читает память игры и не изменяет файлы игры.

#### КАК ПОЛЬЗОВАТЬСЯ
1. Запустите Misa Online (лучше в оконном режиме или окне без рамки) и встаньте у воды.
2. Запустите `MisaAutoFishing.exe`. При первом запуске выберите язык - программа его запомнит (сменить можно в любой момент в списке в правом верхнем углу). Программа запросит права администратора - они нужны, чтобы нажатия клавиш доходили до игры.
3. Нажмите кнопку ВКЛЮЧИТЬ (или F6), затем кликните по окну игры.
4. Чтобы остановить: F6 или кнопка ВЫКЛЮЧИТЬ. Закрытие окна завершает программу.

#### КЛАВИШИ
- **F6** – включить / выключить авторыбалку (работает и в игре)
- **F9** – диагностический скриншот (файлы `debug_*.png` рядом с программой)

#### ВАЖНО
- Следите за энергией профессии в меню профессий (по умолчанию K). При 0 энергии персонаж не сможет рыбачить.
- Во время авторыбалки игра должна быть запущена, а её окно активно. Если кликнуть по другому окну, программа сама встанет на паузу.
- Язык можно сменить в любой момент в выпадающем списке в правом верхнем углу.
- Опция «Поверх всех окон» держит окно программы поверх игры.

#### НАСТРОЙКИ
При первом запуске рядом с программой создаётся файл `config.ini`. В нём можно изменить время ожидания и задержку реакции (`reaction_delay_ms`). После изменений перезапустите программу.

#### ПРОБЛЕМЫ
- Шкала не распознаётся или G нажимается не вовремя: когда шкала на экране, нажмите F9 и приложите файлы `debug_*.png` к issue на GitHub.
- Нажимает немного раньше или позже: измените `reaction_delay_ms` в `config.ini`.
- G ничего не делает в игре: запустите программу от имени администратора и убедитесь, что окно игры активно.

#### ПРЕДУПРЕЖДЕНИЕ
Фанатский инструмент, не связанный с разработчиками Misa Online. Автоматизация игры может нарушать правила игры - используйте на свой страх и риск.

</details>

<details>
<summary><b>Türkçe</b></summary>

#### NE YAPAR
Program oltayı atar (G), balığın vurmasını bekler ve iğne yeşil alanın içindeyken G'ye basar. Sonra oltayı yeniden atar - ve bu böyle devam eder.

Yalnızca ekranı okuyarak çalışır: oyun belleğini okumaz ve hiçbir oyun dosyasını değiştirmez.

#### NASIL KULLANILIR
1. Misa Online'ı başlat (pencere veya kenarlıksız pencere modu önerilir) ve suyun kenarında dur.
2. `MisaAutoFishing.exe`'yi çalıştır. İlk açılışta dilini seç - program bunu hatırlar (sağ üstteki açılır listeden istediğin zaman değiştirebilirsin). Program yönetici izni ister - tuş basışlarının oyuna ulaşması için bu gereklidir.
3. AÇ düğmesine tıkla (veya F6'ya bas), ardından oyun penceresine tıkla.
4. Durdurmak için: F6 veya KAPAT düğmesi. Pencereyi kapatmak programı sonlandırır.

#### TUŞLAR
- **F6** – otomatik balık tutmayı aç / kapat (oyun içinde de çalışır)
- **F9** – tanılama ekran görüntüsü (programın yanında `debug_*.png` dosyaları)

#### ÖNEMLİ
- Meslek enerjini meslek menüsünden kontrol et (varsayılan K). Enerji 0 olursa karakterin balık tutamaz.
- Otomatik balık tutma açıkken oyun çalışıyor ve penceresi etkin olmalı. Başka bir pencereye tıklarsan program kendiliğinden duraklar.
- Dili istediğin zaman sağ üst köşedeki açılır listeden değiştirebilirsin.
- "Her zaman üstte" seçeneği program penceresini oyunun üstünde tutar.

#### AYARLAR
İlk çalıştırmada programın yanında `config.ini` dosyası oluşturulur. Buradan bekleme sürelerini ve tepki gecikmesini (`reaction_delay_ms`) değiştirebilirsin. Değişiklikten sonra programı yeniden başlat.

#### SORUNLAR
- Çubuk algılanmıyor veya G yanlış anda basılıyor: çubuk ekrandayken F9'a bas ve `debug_*.png` dosyalarını GitHub'da bir issue'ya ekle.
- Biraz erken veya geç basıyor: `config.ini` içindeki `reaction_delay_ms` değerini ayarla.
- G oyunda hiçbir şey yapmıyor: programı yönetici olarak çalıştır ve oyun penceresinin etkin olduğundan emin ol.

#### UYARI
Hayran yapımı bir araçtır, Misa Online geliştiricileriyle bağlantısı yoktur. Oyunu otomatikleştirmek oyun kurallarına aykırı olabilir - kullanım riski sana aittir.

</details>

<details>
<summary><b>繁體中文</b></summary>

#### 功能
程式會自動拋竿（G），等待魚上鉤，並在指針進入綠色區域時按下 G。之後再次拋竿，如此不斷循環。

程式只讀取畫面：不會讀取遊戲記憶體，也不會修改任何遊戲檔案。

#### 使用方法
1. 啟動 Misa Online（建議使用視窗模式或無邊框視窗），讓角色站在水邊。
2. 執行 `MisaAutoFishing.exe`。第一次啟動時選擇語言，程式會記住它（可隨時透過右上角的下拉選單切換）。程式會要求系統管理員權限，這樣按鍵才能傳送到遊戲。
3. 點擊「開啟」（或按 F6），然後點擊遊戲視窗。
4. 要停止時：按 F6 或點擊「關閉」。關閉視窗即結束程式。

#### 按鍵
- **F6** – 開啟 / 關閉自動釣魚（在遊戲中也有效）
- **F9** – 診斷截圖（在程式旁產生 `debug_*.png` 檔案）

#### 重要事項
- 請在專業選單（預設為 K）中留意專業能量。能量為 0 時，角色將無法釣魚。
- 自動釣魚開啟時，遊戲必須保持開啟且視窗為作用中。若點擊其他視窗，程式會自動暫停。
- 可隨時透過右上角的下拉選單切換語言。
- 「視窗置頂」選項會讓程式視窗保持在遊戲上方。

#### 設定
第一次執行時，程式旁會建立 `config.ini` 檔案。你可以在其中修改等待時間與反應延遲（`reaction_delay_ms`）。修改後請重新啟動程式。

#### 疑難排解
- 偵測不到量條，或在錯誤的時機按下 G：在量條顯示於畫面上時按 F9，並將 `debug_*.png` 檔案附加到 GitHub 的 issue。
- 按得稍微太早或太晚：調整 `config.ini` 中的 `reaction_delay_ms`。
- G 在遊戲中沒有反應：請以系統管理員身分執行程式，並確認遊戲視窗為作用中。

#### 免責聲明
本工具為玩家自製，與 Misa Online 開發團隊無關。自動化遊戲操作可能違反遊戲規則，使用風險請自行承擔。

</details>
