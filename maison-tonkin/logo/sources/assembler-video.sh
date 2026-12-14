#!/bin/sh
# Assemble les images PNG transparentes du rendu Blender en boucles vidéo sur le fond #171310.
set -e
IN="$1"; OUT="$2"; mkdir -p "$OUT"
BG="color=c=0x171310:s=640x640:r=25[bg];[bg][0:v]overlay=shortest=1,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p"
ffmpeg -y -loglevel error -framerate 25 -i "$IN/f_%04d.png" -filter_complex "$BG" -c:v libx264 -preset veryfast -crf 19 -movflags +faststart -colorspace bt709 -color_primaries bt709 -color_trc bt709 "$OUT/embleme-mt-or.mp4"
ffmpeg -y -loglevel error -framerate 25 -i "$IN/f_%04d.png" -filter_complex "$BG" -c:v libvpx-vp9 -crf 33 -b:v 0 -row-mt 1 -deadline good -cpu-used 4 -colorspace bt709 -color_primaries bt709 -color_trc bt709 "$OUT/embleme-mt-or.webm"
ffmpeg -y -loglevel error -i "$IN/f_0001.png" -filter_complex "color=c=0x171310:s=640x640[bg];[bg][0:v]overlay=shortest=1" -frames:v 1 -c:v libwebp -quality 88 "$OUT/embleme-mt-or-poster.webp"
cp "$IN/f_0040.png" "$OUT/embleme-mt-or-3d-transparent.png"
ls -la "$OUT"
