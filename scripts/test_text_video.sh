#!/bin/bash

ffmpeg -f lavfi -i color=c=blue:s=1280x720:d=5 \
       -vf "drawtext=fontfile=/Windows/Fonts/arial.ttf: \
            text='Teste de vídeo com texto!': fontcolor=white: fontsize=48: x=(w-text_w)/2: y=(h-text_h)/2" \
       -c:v libx264 -pix_fmt yuv420p test_text.mp4
