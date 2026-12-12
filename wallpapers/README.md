# Wallpapers

[**Fern**](fern/3840x2160.jpg) is the original 3840 × 2160 JPEG supplied for
Chrolomi. The stored bytes are unchanged. The photographer and terms of
redistribution were not supplied. The project’s MIT license does not grant
rights to this photograph or its derivatives. Confirm permission before
publishing or redistributing the Fern files.

[**Dew**](dew/original.webp), [**Canopy**](canopy/original.webp) and
[**Midnight**](midnight/original.webp) are the existing companion images made
for this project with OpenAI’s image generator. Each original is a 1672 × 941
WebP. The larger JPEG exports use interpolation and retain the detail of the
source. The [gallery](../README.md#wallpapers) links every size.

## Rebuild the exports

From the repository root, run `bash scripts/wallpapers.sh` with ImageMagick 6
or 7 and WebP support. Desktop files use a proportional resize and a centered
16∶9 crop. The portrait crops center each frond at a separate horizontal
position. The [script](../scripts/wallpapers.sh) also builds 800 × 450 gallery
thumbnails. Original files are read-only inputs. Their [SHA-256 digests](sources.sha256)
and the dimensions of each export are checked by `python3 scripts/validate.py`.
JPEG encoding can vary between ImageMagick builds.

<details>
<summary>Original generation prompts for the three companion images</summary>

The requested dimensions in the prompt differ from the actual output size recorded above.

Use case: photorealistic-natural. Create a cinematic 16:9 horizontal desktop wallpaper, at 2560x1440. A premium, meticulously composed botanical macro photograph in the style of a fine art nature print. Rich realistic microdetail, soft ambient natural light, beautiful shallow focus, organic quiet elegance, matte leaves, subtle natural grain. No text, graphics, interface, border, watermark, people or artificial gradients. No yellowish olive or neon hues.

### [Dew](dew/original.webp)

High key macro of a translucent pale green fern with a few perfect morning dewdrops. Close-up on delicate pinnate fern leaves arching gracefully from the right toward the upper left over a luminous pale misty off-white celadon background. Airy softly backlit morning sunlight brings out its detailed texture and sage veins, pale fresh light sage. Negative space on the left.

### [Canopy](canopy/original.webp)

Close overhead photograph of densely overlapping, deeply lobed, wide dark blue-green hart's tongue and oak-leaf ferns in a shaded gully. Sweep of elongated rippled leaves emerging from the top right in a curving radial fan, wonderfully distinct textures and rounded lobes, deep cool petrol greens with understated patches of light jade grazing the edges in the center. Quiet dark green shadows on the left. No sky, no ground, no light source.

### [Midnight](midnight/original.webp)

A single delicate silvery blue-green fern fiddlehead, partially unfurling in a perfect graceful spiral, rim lit by moonlight from the upper right. Its stem and intricately curled miniature fern fronds, covered by tiny white hairs, are the only thing barely illuminated in the darkness. Isolated against a nearly pitch black background. Macro portrait, positioned at 65% across the frame on the right, with a lot of empty pure black space on the left. Monochrome muted bluish sage highlights, still and ethereal.

</details>
