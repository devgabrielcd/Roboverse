#!/bin/bash
ffmpeg -y -f lavfi -i color=c=black:s=1280x720:d=5 -vf "drawtext=text='ROBOVERSE TEST':fontcolor=white:fontsize=48:x=(w-text_w)/2:y=(h-text_h)/2" test.mp4
