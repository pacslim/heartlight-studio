# Step 1 — Style Test (1–2 weeks)

**Goal:** one placeholder character, toon-shaded, standing in one lit room in UE5. When done you have a locked visual target (reference screenshots + working materials) and know your GPU/VRAM budget.

**Not the goal:** final art, gameplay, LLM, wardrobe. Resist adding them.

---

## Day 1 — Install

| Tool | Why | Where |
|---|---|---|
| Unreal Engine 5.5+ | Engine | Epic Games Launcher |
| VRoid Studio | Fast placeholder anime character | Steam / vroid.com (free) |
| VRM4U plugin | Imports VRoid `.vrm` into UE (mesh, MToon materials, blendshapes, spring-bone hair physics) | GitHub `ruyo/VRM4U` → Releases, pick the build matching your UE version |
| Blender 4.x | Fixes, later real modeling | blender.org |

1. Create a UE project: **Games → Blank**, Blueprint is fine for now (C++ comes in step 2 for the LLM client).
2. Unzip VRM4U into `YourProject/Plugins/VRM4U/`, restart the editor, confirm it's enabled under **Edit → Plugins**.

---

## Days 2–3 — Placeholder character

1. In VRoid: build the character with **clearly adult proportions** (height, body sliders, mature face shape). This also sets your style bar for the final model.
2. Give her one simple default outfit (no need for wardrobe yet).
3. Export **VRM 1.0** (or 0.x if your VRM4U build prefers it).
4. Drag the `.vrm` into the UE Content Browser → VRM4U import dialog → accept defaults.
5. Check what you got:
   - Skeletal mesh + skeleton
   - MToon materials (anime shading baseline)
   - Morph targets (blink, smile, A/I/U/E/O mouth shapes)
   - Hair/skirt physics (spring bones)
6. Drop her in a level, play a mannequin idle animation (retarget via IK Retargeter, or use one of VRM4U's sample animations).

✅ Checkpoint: character visible, animated, hair moves.

---

## Days 4–7 — Toon look (the actual point of this step)

Build it in layers and compare screenshots after each one.

### Layer A — Baseline
Use VRM4U's MToon materials as-is. Screenshot it. This is your "worst case" reference.

### Layer B — Custom cel material (Harvestella/FF-style control)
Do your own stepped lighting so you control the shadow colour and edge sharpness.

1. **Material Parameter Collection** `MPC_Toon` with vector `SunDir` and scalar `ShadowSoftness`.
2. **Blueprint** `BP_ToonSun` placed in the level, referencing the Directional Light:
   `Event Tick → DirectionalLight.GetForwardVector × -1 → Set Vector Parameter Value (MPC_Toon, SunDir)`
3. **Material** `M_ToonBase` (Shading Model: **Unlit**), inputs: BaseColor texture, ShadowTint colour, Threshold, Softness. Custom node (HLSL):

```hlsl
// Inputs: N (VertexNormalWS / PixelNormalWS), L (MPC SunDir), Base, ShadowTint, Threshold, Softness
float ndl = dot(normalize(N), normalize(L)) * 0.5 + 0.5;   // half-lambert
float lit = smoothstep(Threshold - Softness, Threshold + Softness, ndl);
float3 shadowCol = Base * ShadowTint;                       // tinted, not black
return lerp(shadowCol, Base, lit);
```

   Plug the result into **Emissive Color**. Add a Fresnel-based rim light on top (Fresnel → multiply by light colour → add).
4. Make **material instances** per part: skin, hair, eyes, clothes. Skin's ShadowTint should be warm (pinkish/orange), clothing cooler.

> Known limitation: Unlit ignores cast shadows. Good enough for the style test. If you later need cast shadows on the character, switch to a Default Lit material and quantise the lighting instead, or use a toon-shading plugin from Fab.

### Layer C — Outlines
- **Character:** inverted-hull outline as an **Overlay Material** (UE 5.1+, set on the Skeletal Mesh Component):
  - Material: Masked, Two Sided, Unlit, black/dark-tinted emissive
  - World Position Offset = `VertexNormalWS × OutlineWidth` (≈0.1–0.3)
  - Opacity Mask = `1 - TwoSidedSign` → only back faces render, giving the outline
- **Environment:** post-process outline (Sobel on SceneDepth + WorldNormal) in a Post Process Material. Keep it thinner than the character outline.

### Layer D — Face
Faces look wrong with normal lighting. For now: **lower the contrast on face shading** (raise Threshold or flatten normals). Later on: an SDF face-shadow map (the standard anime technique). Note it, but don't build it now.

✅ Checkpoint: side-by-side screenshots of A vs B+C. B+C should look clearly "anime JRPG".

---

## Days 8–10 — The room

1. Simple interior (bedroom/café): blockout with Modeling Mode or cheap Fab assets in a painterly style.
2. Lighting:
   - Directional light (warm) + Sky Light (cool) for a gentle complementary colour split
   - Lumen GI **on but subtle**, or off with baked lighting, whichever reads cleaner with toon shading
   - Exponential Height Fog, light density, for depth
3. **Post Process Volume** (Infinite Extent):
   - Exposure: **Manual**, auto exposure off (toon colours must stay stable)
   - Bloom: low, soft
   - Colour grading: slight saturation boost, warm highlights
   - Vignette: subtle
4. Make two lighting presets: **Day** and **Evening**. The life sim will need time-of-day anyway.

---

## Days 11–14 — Validate & lock

1. **Expressions:** drive blink/smile morph targets from a Blueprint or Sequencer and check they read well under the toon shading.
2. **Capture:** 4–6 reference shots (full body, portrait close-up, day, evening) with Sequencer + Movie Render Queue. These become your art bible.
3. **Performance budget.** This matters because the LLM will share the GPU:
   - `stat fps`, `stat unit`, `stat gpu` in-game at 1080p
   - Check VRAM in Task Manager → Performance → GPU (Dedicated GPU memory)
   - **Target: scene ≤ 6–8 GB VRAM** so a ~5–6 GB quantised 7–8B LLM fits on a 12–16 GB card
4. Write a short **style sheet**: outline width, shadow tint per material type, threshold/softness values, light colours, post settings.

---

## Definition of done

- [ ] Character imported, animated, hair physics working
- [ ] Custom cel material + rim light on all character parts
- [ ] Character outline (overlay) + environment outline (post)
- [ ] Room with Day + Evening lighting presets
- [ ] Facial morphs tested
- [ ] 4–6 reference screenshots saved
- [ ] FPS and VRAM numbers recorded
- [ ] Style sheet written

Then move to **Step 2 — Core prototype** (LLM chat client, interaction mechanic, two outfit swaps).
