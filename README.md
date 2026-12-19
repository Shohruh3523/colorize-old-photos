# 🎨 Colorize Old Photos — AI colorization of black & white photos, offline on your Mac

**[English](#english) · [Русский](#русский)**

Turn old black-and-white family photos into natural color pictures with one command.
Runs **locally** (your photos never leave the computer), uses the Apple GPU on **M1 / M2 / M3 / M4** Macs,
and also works on Windows / Linux (CPU or CUDA).

Based on **[DDColor](https://github.com/piddnad/DDColor)** (ICCV 2023), one of the most realistic open colorization models.

---

## English

### Why this one
- **Faces are not redrawn.** Only color is added; brightness, sharpness and every detail come from your original scan,
  so grandma still looks like grandma.
- **Full resolution.** The model predicts color at 512 px and the color is scaled onto the original image, so a 4K scan stays 4K.
- **Batch mode.** Drop 1 or 1000 photos into `input/`, get `*_color.jpg` in `output/`.
- **One knob.** Colors too pale or too bright? Pass a saturation factor: `python colorize.py 1.3`.
- **Private.** No cloud, no upload, no account.

### Before / after

| Before | After — `python colorize.py` |
|---|---|
| ![before](docs/before.jpg) | ![after](docs/after.jpg) |

<sub>Example photo: Dorothea Lange, *Migrant Mother*, 1936 — public domain, Library of Congress (via Wikimedia Commons). Colorized with default settings, no retouching.</sub>

### Install

1. Python 3.10–3.12 and git.
2. Clone and install:

```bash
git clone https://github.com/Shohruh3523/colorize-old-photos.git
cd colorize-old-photos
python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

3. Download the model weights (~900 MB) into the project folder, keeping the file name `ddcolor_modelscope.pth`:

```bash
curl -L -o ddcolor_modelscope.pth https://github.com/HolyWu/vs-ddcolor/releases/download/model/ddcolor_modelscope.pth
```

### Run

```bash
source venv/bin/activate
python colorize.py          # normal colors
python colorize.py 1.3      # more saturated
python colorize.py 0.8      # softer
```

Put JPG / PNG files into `input/`, results appear in `output/` as `name_color.jpg`.
HEIC (iPhone) photos: export them as JPG first.

### Tips for old, damaged photos
- Crop the scan to the picture itself (no white border or table edge): the model colors the background too.
- Scratches and cracks: retouch them first (any inpainting tool), otherwise they may get a strange tint.
- Very dark or faded scans: fix brightness and contrast before colorizing — the script keeps the original brightness exactly.

### How it works
1. The photo is converted to Lab; the **L** (lightness) channel is kept from the original at full resolution.
2. A 512×512 grayscale copy goes through DDColor (ConvNeXt encoder + dual decoders), which predicts the **a/b** color channels.
3. The color channels are scaled up to the original size and combined with the original L.

### Credits & license
Code in this repo: **MIT** (see `LICENSE`).
`ddc/` is the DDColor architecture by its authors — **Apache 2.0**, see `ddc/LICENSE` and `THIRD_PARTY_NOTICES.md`.
Model weights are downloaded from the authors' release and are not part of this repository.

---

## Русский

### 🎨 Раскраска старых чёрно-белых фото нейросетью — прямо на Mac, без интернета

Одна команда — и старые семейные фото становятся цветными. Работает **локально** (фото никуда не отправляются),
на Mac с чипом **M1 / M2 / M3 / M4** использует видеокарту; на Windows и Linux тоже работает.

В основе — **[DDColor](https://github.com/piddnad/DDColor)** (ICCV 2023), одна из самых реалистичных открытых моделей раскраски.

### Чем хорош
- **Лица не перерисовываются.** Добавляется только цвет; яркость, резкость и все детали — из вашего скана.
- **Полное разрешение.** Цвет считается в 512 px и переносится на оригинал: 4K-скан остаётся 4K.
- **Пачкой.** Кладёте в `input/` хоть 1, хоть 1000 фото — в `output/` получаете `*_color.jpg`.
- **Одна настройка.** Цвета бледные или слишком яркие — `python colorize.py 1.3` (или `0.8`).
- **Приватно.** Никакого облака, загрузки и регистрации.

### До / после

| До | После — `python colorize.py` |
|---|---|
| ![до](docs/before.jpg) | ![после](docs/after.jpg) |

<sub>Фото для примера: Доротея Ланг, «Мать-переселенка», 1936 — общественное достояние, Библиотека Конгресса США (Wikimedia Commons). Раскрашено с настройками по умолчанию, без ретуши.</sub>

### Установка

1. Нужны Python 3.10–3.12 и git.
2. Скачайте проект и установите зависимости:

```bash
git clone https://github.com/Shohruh3523/colorize-old-photos.git
cd colorize-old-photos
python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

3. Скачайте модель (~900 МБ) в папку проекта, имя файла — `ddcolor_modelscope.pth`:

```bash
curl -L -o ddcolor_modelscope.pth https://github.com/HolyWu/vs-ddcolor/releases/download/model/ddcolor_modelscope.pth
```

### Запуск

```bash
source venv/bin/activate
python colorize.py          # обычные цвета
python colorize.py 1.3      # насыщеннее
python colorize.py 0.8      # мягче
```

Фото (JPG / PNG) — в папку `input/`, результат — в `output/` с именем `имя_color.jpg`.
HEIC с iPhone сначала сохраните как JPG.

### Советы для старых и повреждённых фото
- Обрежьте скан по краю снимка (без белой рамки и стола) — иначе модель раскрасит и фон.
- Царапины и трещины сначала заретушируйте (любым инструментом восстановления), иначе они могут получить странный оттенок.
- Тёмные или выцветшие сканы: поправьте яркость и контраст до раскраски — скрипт сохраняет яркость оригинала один в один.

### Как это работает
1. Фото переводится в Lab; канал **L** (яркость) берётся из оригинала в полном разрешении.
2. Копия 512×512 в оттенках серого проходит через DDColor (энкодер ConvNeXt + два декодера) — он предсказывает цвет (**a/b**).
3. Цвет растягивается до размера оригинала и соединяется с исходной яркостью.

### Авторы и лицензия
Код этого репозитория — **MIT** (см. `LICENSE`).
Папка `ddc/` — архитектура DDColor от её авторов, **Apache 2.0** (см. `ddc/LICENSE` и `THIRD_PARTY_NOTICES.md`).
Веса модели скачиваются из релиза авторов и в репозиторий не входят.
