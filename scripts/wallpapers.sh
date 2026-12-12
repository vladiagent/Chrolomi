#!/usr/bin/env bash
# Export from the preserved originals. Crop after a proportional resize.
set -euo pipefail
cd "$(dirname "$0")/../wallpapers"
if command -v magick >/dev/null; then
    resize=(magick)
    inspect=(magick identify)
else
    resize=(convert)
    inspect=(identify)
fi

for flavor in dew fern canopy midnight; do
    source_path="$flavor/original.webp"
    case "$flavor" in
        dew)      focus=61 ;;
        fern)     focus=50; source_path="fern/3840x2160.jpg" ;;
        canopy)   focus=59 ;;
        midnight) focus=65 ;;
    esac
    for size in 1920x1080 3840x2160 1080x2340; do
        output="$flavor/$size.jpg"
        if [[ "$source_path" == "$output" ]]; then continue; fi
        if [[ "$size" == 1080x2340 ]]; then
            # Keep each focal point centered in the narrower portrait frame.
            read -r width height < <("${inspect[@]}" -format '%w %h\n' "$source_path")
            left=$((width * 2340 * focus / height / 100 - 540))
            frame=(-crop "1080x2340+${left}+0" +repage)
        else
            frame=(-gravity center -extent "$size")
        fi
        "${resize[@]}" "$source_path" -filter Lanczos -resize "$size^" "${frame[@]}" \
            -strip -sampling-factor 4:4:4 -quality 93 "$output"
        printf '%s\n' "$output"
    done
    "${resize[@]}" "$flavor/1920x1080.jpg" -resize 800x450 -strip -quality 88 "$flavor/preview.jpg"
done
