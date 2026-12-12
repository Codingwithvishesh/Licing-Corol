# Living Coral

Coral that grows by itself. Two chemicals, two rules, and a reaction-diffusion simulation in Python.

Part of the **100 Days of Code** series by **Coding with Vishesh** (@codingwithvishesh).

## Tech
numpy

## Setup
```bash
pip install pillow numpy imageio imageio-ffmpeg
```

## Run
```bash
python main.py
```

## Video (auto-saved)
When the run finishes, a vertical 1080x1920 (9:16) video named **living_coral.mp4** is saved in this same folder, ready to upload as an Instagram Reel.
The footer "made with ❤️ codingwithvishesh" is already added at the bottom of the video.
No window opens. Rendering takes about 1 to 2 minutes and the terminal shows the progress (`Rendering frame 1/480 ...`).

## How it works
Two virtual chemicals spread, react and feed each other (the Gray-Scott model, the math behind animal stripes and spots). Python simulates it thousands of times, and coral-like patterns grow out of a few drops.

## Settings (top of main.py)
- `FEED`, `KILL`: the two numbers that decide the pattern (try 0.037 and 0.06 for a different look)
- `SEEDS`: how many drops the coral starts from
- `STEPS_PER_FRAME`: simulation speed, `SECONDS`: length of the video
- `COLORS`: the 5 colors of the palette

## Follow
Instagram: @codingwithvishesh
