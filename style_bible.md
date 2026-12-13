# Heartlight House Style

The house style is **clean anime cel shading**: crisp lineart, soft two-tone shading, saturated but not neon colours, confident full-body poses on a plain backdrop. It sits between test styles A (soft JRPG) and C (anime cel). The reference images are the three favourites below.

## Reference images (the target look)

| Image | File | Seed |
|---|---|---|
| Kaori, Night-in | `art/characters/kaori_nightin.webp` | 843418390 |
| Seren, everyday | `art/characters/seren_portrait.webp` | 1065944077 |
| Ys, Night-in | `art/characters/ys_nightin.webp` | 3333052185 |

| Mira, everyday | `art/mira_portrait_hires.webp` | 4076327379 |

Mira style ranking (user's pick): **1. her original portrait** (house style) → 2. style B modern fantasy (`art/styles/style_B_modern_fantasy.webp`) → 3. style A soft JRPG (`art/styles/style_A_soft_jrpg.webp`). B and A are alternatives for special illustrations such as event key art; C and D are not used.

All of these: model **Animagine XL**, sampler k_euler_a, Karras, CFG 6.5, 40 steps, clip skip 2, 832×1216, hires fix, upscaler RealESRGAN_x4plus_anime_6B.

## Prompt template

```
masterpiece, best quality, 1girl, solo, single character, one figure only,
mature female, adult woman, full body, standing,
<POSE>, <EXPRESSION>,
<CHARACTER LOOK>,
<OUTFIT>,
cel shading, fantasy jrpg character design, simple background, plain <CHROMA> background
### lowres, worst quality, bad anatomy, bad hands, extra arms, extra hands, three arms,
extra fingers, missing fingers, extra legs, bad feet, missing toes,
character sheet, reference sheet, multiple views, chibi, small figures, multiple girls,
text, logo, watermark, signature
```

For lingerie / Night-in looks, add to the negative: `topless, exposed breasts, nipples, nude, naked`, and say "fully covering her chest" in the outfit.

**Always check there is exactly one ` ### `.** It separates positive from negative. Without it the negatives become positives (that bug produced explicit images once).

## Character locks

| Character | Look | Chroma background |
|---|---|---|
| Mira (24) | very long wavy lavender hair, blue-violet eyes, (large round glasses:1.3) | light yellow or green |
| Lys (22) | long golden blonde hair, high side ponytail, amber eyes, tall | light blue |
| Seren (26) | long sea-glass teal hair in a loose side braid with small shells, amber eyes, sun-kissed skin | light pink |
| Kaori (28) | long straight silver-white hair (low ponytail at work, loose at night), crimson eyes, tall athletic, faint scar on cheek | light green |
| Ys (30) | copper-red high ponytail, green eyes, freckles, tanned, muscular | light blue |

Pick a chroma background that appears nowhere in the outfit, so the local cut-out stays clean.

## Workflow

1. Generate on AI Horde one job at a time (`horde_batch.py`), 10 s pause between jobs.
2. Check every image: arm/hand/foot count, glasses on Mira, no nudity, single figure.
3. Cut out: local chroma flood-fill (`cutout.ps1`). If clothing is close to the background colour, use AI Horde `strip_background`, then restore thin props (staffs, hammers) from the original.
4. Composite onto a background (`scene.ps1`) to check the edges.
5. For consistency later: image-to-image from the reference image of that character instead of starting from text.
