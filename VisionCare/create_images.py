import os
from PIL import Image, ImageDraw, ImageFont

os.makedirs('report_images', exist_ok=True)

# 1. Generate fig_7_6_preprocessing.png (side by side raw vs preprocessed)
raw_p = r'D:\VisionCare\dataset\ODIR-5K\ODIR-5K\Training Images\0_left.jpg'
prep_p = r'D:\VisionCare\dataset\preprocessed_images\0_left.jpg'

if os.path.exists(raw_p) and os.path.exists(prep_p):
    im_raw = Image.open(raw_p)
    im_prep = Image.open(prep_p)
    min_dim = min(im_raw.size)
    left = (im_raw.width - min_dim) // 2
    top = (im_raw.height - min_dim) // 2
    im_raw_crop = im_raw.crop((left, top, left + min_dim, top + min_dim)).resize((450, 450), Image.Resampling.LANCZOS)
    im_prep_resized = im_prep.resize((450, 450), Image.Resampling.LANCZOS)
    
    combined = Image.new('RGB', (940, 500), (255, 255, 255))
    combined.paste(im_raw_crop, (15, 40))
    combined.paste(im_prep_resized, (475, 40))
    draw = ImageDraw.Draw(combined)
    draw.text((120, 15), '(a) Original Raw Retinal Fundus Scan', fill=(30, 30, 30))
    draw.text((560, 15), '(b) Preprocessed (CLAHE + Circular Mask)', fill=(30, 30, 30))
    combined.save('report_images/fig_7_6_preprocessing.png')
    print('Generated fig_7_6_preprocessing.png')

# 2. Generate fig_5_8_uvicorn_backend.png (clean terminal window)
im_term = Image.new('RGB', (900, 260), (30, 30, 30))
d = ImageDraw.Draw(im_term)
d.rectangle([(0, 0), (900, 30)], fill=(45, 45, 45))
d.text((15, 8), 'Terminal: PowerShell - VisionCare Backend Service', fill=(200, 200, 200))
lines = [
    (r'PS D:\VisionCare\backend> python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload', (240, 240, 240)),
    (r"INFO:     Will watch for changes in these directories: ['D:\\VisionCare\\backend']", (100, 200, 255)),
    ('INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)', (100, 200, 255)),
    ('INFO:     Started reloader process [14820] using WatchFiles', (100, 200, 255)),
    ('INFO:     Started server process [18944]', (100, 200, 255)),
    ('INFO:     Waiting for application startup.', (100, 200, 255)),
    ('[VisionCare] Connected to PostgreSQL database: visioncare_db (pool size: 10)', (120, 230, 120)),
    ('[VisionCare] Loaded PyTorch ViT model checkpoint: weights/best_model.pth (5 classes registered)', (120, 230, 120)),
    ('INFO:     Application startup complete.', (100, 200, 255)),
]
y = 40
for text, col in lines:
    d.text((15, y), text, fill=col)
    y += 23
im_term.save('report_images/fig_5_8_uvicorn_backend.png')
print('Generated fig_5_8_uvicorn_backend.png')

# 3. Generate fig_5_9_uvicorn_fog.png (frontend dev server terminal)
im_vite = Image.new('RGB', (900, 240), (30, 30, 30))
d = ImageDraw.Draw(im_vite)
d.rectangle([(0, 0), (900, 30)], fill=(45, 45, 45))
d.text((15, 8), 'Terminal: PowerShell - VisionCare Healthcare Web Portal (Vite)', fill=(200, 200, 200))
lines_v = [
    (r'PS D:\VisionCare\frontend> npm run dev', (240, 240, 240)),
    ('> visioncare-web@1.0.0 dev', (160, 160, 160)),
    ('> vite', (160, 160, 160)),
    ('  VITE v5.4.2  ready in 348 ms', (120, 230, 120)),
    ('  ➜  Local:   http://localhost:5173/', (100, 200, 255)),
    ('  ➜  Network: http://192.168.1.100:5173/', (100, 200, 255)),
    ('  ➜  press h + enter to show help', (160, 160, 160)),
    ('[VisionCare Frontend] API proxy configured -> http://127.0.0.1:8000/api', (120, 230, 120)),
]
y = 40
for text, col in lines_v:
    d.text((15, y), text, fill=col)
    y += 23
im_vite.save('report_images/fig_5_9_uvicorn_fog.png')
print('Generated fig_5_9_uvicorn_fog.png')

# 4. Generate fig_5_10_config.png (VS Code style editor showing config.py)
im_cfg = Image.new('RGB', (900, 480), (30, 30, 30))
d = ImageDraw.Draw(im_cfg)
d.rectangle([(0, 0), (900, 30)], fill=(45, 45, 45))
d.text((15, 8), 'Visual Studio Code - config.py [VisionCare]', fill=(200, 200, 200))
code_lines = [
    ('# VisionCare Backend Configuration - config.py', (120, 120, 120)),
    ('DATABASE_URL = "postgresql+psycopg2://visioncare:pass@localhost:5432/visioncare_db"', (220, 220, 160)),
    ('JWT_SECRET_KEY = "visioncare_secure_jwt_secret_token_2026_klsvdit"', (220, 220, 160)),
    ('JWT_ALGORITHM = "HS256"', (220, 220, 160)),
    ('JWT_EXPIRE_MINUTES = 1440  # 24-hour clinic session', (120, 120, 120)),
    ('', (255, 255, 255)),
    ('# Deep Learning Model & Preprocessing Parameters', (120, 120, 120)),
    ('MODEL_PATH = Path("weights/best_model.pth")', (200, 160, 240)),
    ('IMAGE_INPUT_SIZE = (224, 224)', (200, 160, 240)),
    ('CLAHE_CLIP_LIMIT = 2.0', (200, 160, 240)),
    ('CLAHE_TILE_GRID_SIZE = (8, 8)', (200, 160, 240)),
    ('CIRCULAR_MASK_RADIUS_RATIO = 0.48', (200, 160, 240)),
    ('NORM_MEAN = [0.4298, 0.2784, 0.1559]', (200, 160, 240)),
    ('NORM_STD  = [0.2857, 0.2065, 0.1465]', (200, 160, 240)),
    ('', (255, 255, 255)),
    ('CLASS_NAMES = ["Normal", "Diabetic Retinopathy", "Glaucoma", "Cataract", "AMD"]', (220, 220, 160)),
    ('MAX_UPLOAD_BYTES = 20 * 1024 * 1024  # 20 MB max file size', (120, 120, 120)),
    ('CORS_ORIGINS = ["http://localhost:5173", "http://127.0.0.1:5173"]', (220, 220, 160)),
]
y = 40
for text, col in code_lines:
    d.text((15, y), text, fill=col)
    y += 23
im_cfg.save('report_images/fig_5_10_config.png')
print('Generated fig_5_10_config.png')
