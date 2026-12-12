"""
Living Coral - a Gray-Scott reaction-diffusion simulation
Two chemicals feed and eat each other. Out of two simple rules, coral-like patterns grow by themselves.
Saves ONE vertical video (living_coral.mp4) in this same folder.
Run:  python main.py
Needs: pip install numpy pillow imageio imageio-ffmpeg
"""
import os

import numpy as np
from PIL import Image
import imageio.v2 as imageio

import recorder                         # only used for the footer text

try:
    HERE = os.path.dirname(os.path.abspath(__file__))
except NameError:                       # IDLE / Jupyter have no __file__
    HERE = os.getcwd()

# ---------- settings ----------
FPS, SECONDS = 30, 16
FRAMES = FPS * SECONDS
GRID_W, GRID_H, SCALE = 270, 480, 4     # 270 x 480 cells, shown 4x bigger = 1080 x 1920
STEPS_PER_FRAME = 14                    # simulation steps between two video frames
FEED, KILL = 0.0545, 0.062              # the two numbers that decide the pattern (try 0.037 / 0.06)
DU, DV = 1.0, 0.5                       # how fast each chemical spreads
SEEDS = 36
rng = np.random.default_rng(5)

# ---------- start: chemical U everywhere, a few drops of chemical V ----------
U = np.ones((GRID_H, GRID_W))
V = np.zeros((GRID_H, GRID_W))
for _ in range(SEEDS):
    y, x = rng.integers(20, GRID_H - 20), rng.integers(20, GRID_W - 20)
    s = rng.integers(3, 7)
    U[y - s:y + s, x - s:x + s] = 0.5
    V[y - s:y + s, x - s:x + s] = 0.25
V += rng.random(V.shape) * 0.02


def laplacian(Z):
    """How different a cell is from its 8 neighbours."""
    return (-Z
            + 0.2 * (np.roll(Z, 1, 0) + np.roll(Z, -1, 0) + np.roll(Z, 1, 1) + np.roll(Z, -1, 1))
            + 0.05 * (np.roll(np.roll(Z, 1, 0), 1, 1) + np.roll(np.roll(Z, 1, 0), -1, 1)
                      + np.roll(np.roll(Z, -1, 0), 1, 1) + np.roll(np.roll(Z, -1, 0), -1, 1)))


def step():
    global U, V
    uvv = U * V * V
    U = U + DU * laplacian(U) - uvv + FEED * (1 - U)
    V = V + DV * laplacian(V) + uvv - (FEED + KILL) * V


# ---------- colours: indigo -> violet -> pink -> orange -> cream ----------
STOPS = [0.00, 0.22, 0.45, 0.70, 1.00]
COLORS = np.array([(8, 4, 24), (88, 20, 124), (232, 52, 122), (255, 156, 52), (255, 246, 205)], dtype=float)
LUT = np.stack([np.interp(np.linspace(0, 1, 1024), STOPS, COLORS[:, c]) for c in range(3)], axis=1)


def to_rgb():
    t = np.clip(V / 0.45, 0, 1)
    rgb = LUT[(t * 1023).astype(int)]
    gy, gx = np.gradient(V)                              # light from the top left gives a 3D look
    light = np.clip(1 - 9 * (gx + gy), 0.55, 1.5)
    rgb = np.clip(rgb * light[..., None], 0, 255).astype(np.uint8)
    return np.asarray(Image.fromarray(rgb).resize((GRID_W * SCALE, GRID_H * SCALE), Image.BICUBIC))


# ---------- run and record ----------
for _ in range(500):                                     # let the first drops spread
    step()

out = os.path.join(HERE, "living_coral.mp4")
writer = imageio.get_writer(out, fps=FPS, codec="libx264", quality=8, macro_block_size=1,
                            pixelformat="yuv420p", ffmpeg_params=["-movflags", "+faststart"])
try:
    for f in range(FRAMES):
        for _ in range(STEPS_PER_FRAME):
            step()
        writer.append_data(recorder.footer_array(to_rgb(), backdrop=True))
        if f % 30 == 0 or f == FRAMES - 1:
            print(f"Rendering frame {f + 1}/{FRAMES}", flush=True)
finally:
    writer.close()
print("Done ->", out)
