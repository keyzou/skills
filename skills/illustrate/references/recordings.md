# Recordings

Record when the point only exists over time: an interaction, an animation, a race, a state that flickers. Keep the clip under 15 s and show one action. A long clip is a tutorial nobody scrubs through.

## Capture

- **A page the user can see in a T3 preview tab** (their login, their state): `preview_recording_start`, drive the page with `preview_act`, then `preview_recording_stop`. It returns a local video path (50 MiB max). Convert it to MP4 below.
- **A scripted flow on any URL or local file**: `scripts/rec.mjs` writes an MP4 directly.

```sh
node ~/.agents/skills/illustrate/scripts/rec.mjs <url> <out.mp4> [--width 1200] [--height 800] [--dark] -- <step>...
#   steps: wait:MS  click:SEL  hover:SEL  type:SEL=TEXT  press:KEY  scroll:PX  mark:SEL
node rec.mjs file:///abs/path/guide.html guide-search.mp4 -- \
  wait:600 'click:text=Comment lire ce guide' wait:1200 'type:input[placeholder*="Mining"]=Deadmines' wait:1500
```

It uses Chromium's screencast and the system ffmpeg. Playwright's own `recordVideo` fails here because it wants a separately downloaded ffmpeg. Frames arrive only on repaint, and the script holds each one for its real duration. Put a `wait:` after each step so the reader can see what happened.

## Convert

Send MP4 by default: T3 Code plays it inline, and it is about 15× smaller than a GIF (4 s test clip: 47 KB MP4 against 690 KB GIF).

```sh
ffmpeg -loglevel error -y -i in.webm -vf "fps=24,scale=960:-2" \
  -c:v libx264 -pix_fmt yuv420p -movflags +faststart out.mp4
```

Use a GIF only where video does not play, such as a GitHub comment or a README:

```sh
ffmpeg -loglevel error -y -i in.mp4 \
  -vf "fps=12,scale=720:-1:flags=lanczos,split[a][b];[a]palettegen=stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=4" \
  -loop 0 out.gif
```

To trim, add `-ss 1.5 -to 6` before `-i`.

## Check

Pull 3 frames (start, middle, end), stack them, and read the result:

```sh
ffmpeg -loglevel error -y -i out.mp4 -vf "select='eq(n\,5)+eq(n\,50)+eq(n\,110)'" -fps_mode passthrough f%d.png
magick f1.png f2.png f3.png -resize 400x -append strip.png
```

The clip passes when every step is visible in some frame and the page was fully loaded in the first one.
