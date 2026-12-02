# extract-frames-py

Extrae frames de un video con OpenCV.

## Configuración rápida

```bash
# (Debian/Ubuntu, una sola vez) habilitar venv para Python 3.14
sudo apt install python3.14-venv

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Uso

```bash
# Todos los frames
python extract_frames.py --input ruta/al/video.mp4 --output frames

# Un frame cada 30 (omite 29 entre capturas)
python extract_frames.py --input video.mp4 --steps 29 --output frames

# --format png opcional
python extract_frames.py --input video.mp4 --steps 9 --output frames --format png
```

Argumentos:

| Flag | Descripción | Default |
|---|---|---|
| `--input` | Ruta del archivo de video | (requerido) |
| `--steps` | Frames a omitir entre capturas | `0` |
| `--output` | Carpeta destino (se crea si no existe) | (requerido) |
| `--format` | `jpg` o `png` | `jpg` |

Las imágenes se nombran `<video>_frame_000000.jpg`, `<video>_frame_000030.jpg`, … (p. ej. `clip_frame_000030.jpg` para `clip.mp4`), usando el índice real del frame en el video. Así varios videos pueden compartir la misma carpeta de salida sin pisarse.
