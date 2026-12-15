#!/bin/sh
# Prepare a README still from a local copy of the author's original image.
set -eu
if [ "$#" -ne 2 ]; then
    echo "Usage: sh scripts/thumbnail.sh ENTRY-ID SOURCE-IMAGE" >&2
    exit 2
fi
case "$1" in
    ''|*[!a-z0-9-]*|-*|*-|*--*) echo "Invalid entry ID" >&2; exit 2 ;;
esac
dir="$(dirname "$0")/../assets/thumbnails"
mkdir -p "$dir"
tmp=$(mktemp "$dir/.crop.XXXXXXXX")
trap 'rm -f "$tmp"' EXIT
# Keep the largest whole 16:9 rectangle. Each opposite margin differs by at
# most one pixel. Downsample only large previews, without stretching.
unit='min(trunc(iw/16),trunc(ih/9))'
crop="crop=w='16*$unit':h='9*$unit':x='floor((iw-ow)/2)':y='floor((ih-oh)/2)':exact=1"
ffmpeg -nostdin -v error -f image2pipe -protocol_whitelist pipe -i pipe:0 \
    -vf "format=yuvj444p,$crop,scale=w='min(iw,960)':h=-1:flags=lanczos,setsar=1" \
    -frames:v 1 -map_metadata -1 -c:v mjpeg -q:v 2 -f image2pipe pipe:1 < "$2" > "$tmp"
test -s "$tmp"
chmod 644 "$tmp"
mv "$tmp" "$dir/$1.jpg"
