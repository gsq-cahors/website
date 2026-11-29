#!/usr/bin/env bash
# Scale down the images in content/images so the published site stays light.
#
# - Resizes in place: any image whose longest side exceeds MAX (default 1600px)
#   is scaled down to MAX; smaller images are left untouched.
# - Re-encodes JPEGs at QUALITY (default 82) with orientation applied and
#   metadata stripped (EXIF/GPS removed — photos are published publicly).
# - Safe to re-run: already-small images are skipped.
#
# Usage:
#   scripts/resize-images.sh            # resize content/images in place
#   scripts/resize-images.sh --dry-run  # report what would change, touch nothing
#
# Tunables via environment:
#   MAX=1600 QUALITY=82 scripts/resize-images.sh

set -euo pipefail

MAX="${MAX:-1600}"
QUALITY="${QUALITY:-82}"
DRY_RUN=0
[[ "${1:-}" == "--dry-run" ]] && DRY_RUN=1

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
IMAGES_DIR="${SCRIPT_DIR}/../content/images"

command -v magick >/dev/null || { echo "error: ImageMagick (magick) not found" >&2; exit 1; }

total_before=0
total_after=0
resized=0
skipped=0

# Print bytes in human-readable form
hr() {
    local b=$1
    if (( b >= 1048576 )); then printf '%.1f MB' "$(echo "scale=1; $b/1048576" | bc)"
    else printf '%.0f KB' "$(echo "scale=0; $b/1024" | bc)"; fi
}

while IFS= read -r -d '' img; do
    before=$(stat -c%s "$img")

    # Longest side of the image
    dims=$(magick identify -format '%w %h' "$img" 2>/dev/null) || { echo "SKIP (unreadable): $img"; continue; }
    read -r w h <<<"$dims"
    (( w > h )) && longest=$w || longest=$h

    if (( longest <= MAX )); then
        skipped=$((skipped+1))
        continue
    fi

    if (( DRY_RUN )); then
        echo "would resize: $img  (${w}x${h}, $(hr "$before"))"
        resized=$((resized+1))
        continue
    fi

    tmp="${img}.resized.$$"
    magick "$img" -auto-orient -resize "${MAX}x${MAX}>" \
        -strip -quality "$QUALITY" "$tmp"
    after=$(stat -c%s "$tmp")
    mv "$tmp" "$img"

    resized=$((resized+1))
    total_before=$((total_before + before))
    total_after=$((total_after + after))
    echo "resized: $img  ${w}x${h} -> ${MAX}px max  $(hr "$before") -> $(hr "$after")"
done < <(find "$IMAGES_DIR" -type f \( -iname '*.jpg' -o -iname '*.jpeg' -o -iname '*.png' \) -print0)

echo
if (( DRY_RUN )); then
    echo "dry run: $resized image(s) would be resized, $skipped already small enough"
else
    echo "done: $resized resized, $skipped already small enough"
    if (( resized > 0 )); then
        echo "images size: $(hr "$total_before") -> $(hr "$total_after") (saved $(hr "$((total_before - total_after))")"
    fi
fi
