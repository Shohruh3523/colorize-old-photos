# Раскраска ч/б фото нейросетью DDColor на Mac (M1/M2/M3).
# Фото кладёте в папку input, результат появляется в папке output.
# Яркость и все детали берутся из оригинала — меняется только цвет, лица не перерисовываются.
import os, sys, glob, numpy as np, cv2, torch, torch.nn.functional as F
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ddc.ddcolor_arch import DDColor

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL = os.path.join(HERE, 'ddcolor_modelscope.pth')
SIZE = 512
SAT = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0   # насыщенность: 0.8 бледнее, 1.2 ярче

dev = torch.device('mps' if torch.backends.mps.is_available() else 'cpu')
print('Устройство:', dev)
if not os.path.exists(MODEL):
    sys.exit('Нет файла модели ddcolor_modelscope.pth рядом со скриптом — см. README.\n'
             'Model file ddcolor_modelscope.pth not found next to the script — see README.')
net = DDColor(input_size=(SIZE, SIZE), num_output_channels=2, last_norm='Spectral', num_queries=100)
net.load_state_dict(torch.load(MODEL, map_location='cpu')['params'], strict=False)
net.eval().to(dev)

os.makedirs(os.path.join(HERE, 'output'), exist_ok=True)
files = sorted(sum([glob.glob(os.path.join(HERE, 'input', e)) for e in ('*.jpg', '*.jpeg', '*.png', '*.JPG', '*.JPEG', '*.PNG', '*.heic', '*.HEIC')], []))
if not files:
    sys.exit('Папка input пустая — положите туда фото.')
for f in files:
    im = cv2.imread(f)
    if im is None:
        print('Не открыть (если HEIC — сохраните как JPG):', f); continue
    h, w = im.shape[:2]
    rgb = cv2.cvtColor(im, cv2.COLOR_BGR2RGB).astype(np.float32) / 255
    small = cv2.resize(rgb, (SIZE, SIZE), interpolation=cv2.INTER_AREA)
    Ls = cv2.cvtColor(small, cv2.COLOR_RGB2LAB)[:, :, 0]
    gray = cv2.cvtColor(np.dstack([Ls, np.zeros_like(Ls), np.zeros_like(Ls)]).astype(np.float32), cv2.COLOR_LAB2RGB)
    with torch.inference_mode():
        ab = net(torch.from_numpy(gray).permute(2, 0, 1)[None].to(dev)).cpu()
    ab = F.interpolate(ab, (h, w), mode='bilinear')[0].permute(1, 2, 0).numpy() * SAT
    L = cv2.cvtColor(rgb, cv2.COLOR_RGB2LAB)[:, :, :1]           # яркость оригинала
    out = cv2.cvtColor(np.concatenate([L, ab], 2).astype(np.float32), cv2.COLOR_LAB2BGR)
    name = os.path.splitext(os.path.basename(f))[0] + '_color.jpg'
    cv2.imwrite(os.path.join(HERE, 'output', name), np.clip(out * 255, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 96])
    print('Готово:', name)
print('Все фото в папке output.')
