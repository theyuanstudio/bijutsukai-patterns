---
name: make-shin-bijutsukai-patterns
description: Transform an uploaded photograph, illustration, object, botanical subject, landscape, or other source image into a generated decorative pattern inspired by the design logic of the Meiji-period Japanese magazine Shin-Bijutsukai (新美術海) and traditional color woodblock printing. Use when the user asks to turn an image into a woodblock, mokuhanga, Japanese pattern-book, textile, wallpaper, wrapping-paper, surface-design, or repeating-pattern image. Generate the final raster image by default, not only a prompt.
---

# Make Shin Bijutsukai Patterns

Transform the source image into an original decorative pattern using carved abstraction, modular motifs, flat color separations, rhythmic repetition, and print-material character. Preserve the source's identity without copying a historical plate.

Read [references/visual-system.md](references/visual-system.md) before composing the prompt. When the source contains two or more usable subjects, or the requested design uses overlapping or interlocking motifs, also read [references/motif-composition.md](references/motif-composition.md). Use these formal principles as a design system, not as decorative vocabulary to recite.

## Default Policy

- Use the built-in image-generation capability.
- Treat the uploaded image as the edit target or primary visual reference. Inspect it before generation.
- Default to **recognizable abstraction**: retain the source's defining silhouette, gesture, or relationship while simplifying photographic detail.
- Default to a **hybrid Shin-Bijutsukai pattern-book language**, emphasizing formal qualities rather than claiming an exact historical reproduction.
- Default to **refined pattern-book finesse**: slender descriptive lines, economical shapes, poised asymmetry, patterned interior details, and generous quiet ground. Favor the delicacy of a design plate over the force of a contemporary poster.
- Treat finesse as **selective articulation, not either maximal density or minimal flatness**. Every visible detail must be plausible as a carved key block or a separate color block, but retain enough nested structure, contour variation, negative cuts, and localized pattern to make focal motifs feel resolved. Simplify photographic texture without reducing complex subjects to generic symbols.
- Default to a square, full-frame pattern swatch without a product mockup.
- For repeat patterns, run `scripts/test_pattern_edges.py` after generation. Do not call a pattern seamless unless the test passes.
- Generate the image unless the user explicitly requests prompt-only.

## Source-Image Reading

Extract only what can become pattern structure:

1. **Primary motif** — the most distinctive subject, contour, gesture, or object.
2. **Secondary motif** — one supporting fragment such as a leaf, shadow shape, texture, or environmental clue.
3. **Characteristic line** — the curve, diagonal, branching path, fold, or directional rhythm that makes the source recognizable.
4. **Value map** — reduce the image to three or four major light-dark masses.
5. **Color seed** — select one or two meaningful colors from the source; reinterpret the rest through a restrained print palette.
6. **Emotional quality** — calm, animated, lyrical, austere, seasonal, playful, nocturnal, or monumental.

Do not reproduce every object or background detail. For a complex photograph, identify one central imageable relationship rather than illustrating the whole scene.

## Transformation Invariants

Every output must include:

- one clearly recognizable source-derived motif;
- one repeated, echoed, cropped, mirrored, rotated, or rhythmically displaced motif family;
- flat, layered color regions that behave like separate carved blocks;
- organic irregularity in contours or ink coverage;
- a limited palette of 3–6 colors including the paper or ground;
- a deliberate relationship between pattern density and open ground;
- material evidence of hand printing, used selectively;
- no photographic lighting, lens effects, or glossy digital finish.

Preserve source identity through silhouette and rhythm, not literal realism.

## Pattern Recipe

Choose one option from each axis before writing the prompt. Vary the grammar when recent outputs are visible.

### Repeat Structure

- **asymmetric toss** — motifs drift at varied rotations with irregular breathing room;
- **half-drop botanical** — staggered rows create a textile-like repeat;
- **interlocking lattice** — organic motifs inhabit or break a geometric scaffold;
- **flowing diagonal** — branches, waves, folds, or movement travel across the tile;
- **layered field** — large abstract color masses sit behind smaller motifs;
- **medallion constellation** — framed or circular motif islands float across open ground;
- **border rhythm** — a directional frieze or edge-oriented repeat when requested;
- **placement plate** — a non-seamless, page-like composition only when the user prefers an art print over a repeat.

### Motif Treatment

- simplified silhouette;
- carved contour with internal line economy;
- flat color fragment;
- negative-space cutout;
- botanical or geometric metamorphosis;
- cropped specimen;
- layered translucent block impression;
- alternating detailed and reduced versions of the same motif.

Prefer motifs with a graceful outer contour and one controlled internal system: fine parallel lines, small checks, dots, veins, or a restrained color inset. Avoid enlarging every motif into a blunt solid silhouette.

Give each motif family one primary internal-detail system and, when needed, one secondary system confined to focal motifs. Fully articulate roughly one-third of repeats, use moderate detail on another third, and leave the rest quieter—but not necessarily featureless. At normal viewing size, detail should create hierarchy and material richness without becoming generated micro-texture.

### Scale Relationship

- one hero motif with small echoes;
- two-scale alternation;
- evenly paced small motifs;
- oversized cropped forms with tiny counterpoints;
- dense-to-open gradient;
- motif inside motif.

### Motif Relationship

- independent echoes;
- layered overlap with clear front/middle/back order;
- weave with two or three alternating crossings;
- motif inside motif;
- shared contour or hinge for intentionally abstract treatment;
- metamorphic handoff where one motif's detail becomes another motif.

Choose one primary relationship and at most one secondary relationship. Default to layered overlap for different real-world subjects: preserve each motif as a complete, anatomically coherent object while allowing substantial occlusion. Use shared contours, fusion, or metamorphosis only when the user requests stronger abstraction or the source naturally supports it. For multi-subject sources, do not default to scattering separate icons. Connect neighboring layered groups into one field; do not repeat self-contained motif islands with empty ground around each one.

### Print Character

- crisp key-block plus soft color blocks;
- dry-brush wood grain;
- bokashi-like tonal fade;
- gentle ink bleed;
- slight registration shift;
- uneven pressure and pigment pooling;
- metallic-looking accent used sparingly;
- fibrous washi-like paper ground.

### Palette Logic

- ai indigo / gofun shell white / beni red / yamabuki yellow / sumi;
- asagi blue-green / toki pale pink / hiwa yellow-green / warm paper;
- rokusho mineral green / kuchiba ochre-brown / enji crimson / pale gray-blue;
- hanada blue / persimmon orange / sakura pink / charcoal brown;
- source-derived palette reduced to four carved color blocks;
- near-monochrome plus one saturated accent when requested.

Treat these as working print-color families, not rigid digital swatches. Build a hierarchy: one light paper field, one dark drawing color, one or two softened middle colors, and one clear accent. Keep at least half the image in quiet or light values unless the user explicitly requests a dark-ground design. Let the source influence one hue, but translate it into the chosen traditional family.

Avoid defaulting every output to beige, indigo, and red. Avoid neon primaries, equal-area rainbow palettes, harsh complementary clashes across large regions, and near-black grounds by default. Strong contrast should appear as a precise accent, fine key line, or localized interruption—not as uniformly loud saturation.

## Prompt Compiler

Write the final generation prompt as four compact paragraphs in this order:

1. **Output and repeat:** square pattern swatch, repeat structure, motif density, open-ground ratio, and whether the design should read as a seamless repeat or placement plate.
2. **Source transformation:** name the retained subject features, primary and secondary motifs, abstraction level, motif treatments, scale relationship, and directional rhythm.
3. **Color and craft:** specify the 3–6 color palette, carved block separation, contour behavior, paper ground, selected printing irregularities, and any restrained accent.
4. **Finish and avoids:** require a flat scanned print appearance and state the negative constraints.

Use concrete, pixel-visible language. Do not include historical exposition, citations, percentages that do not affect composition, or a list of every possible print technique.

In paragraph 3, state the carving budget explicitly: one key-line system, one primary interior pattern, an optional secondary pattern limited to focal motifs, and layered color blocks. Limit petals, feathers, bark, roots, fur, and foliage to grouped repeatable marks rather than literal texture, while preserving enough mid-scale construction to avoid generic flat icons.

## Generation Workflow

1. **Confirm the image input.**
   - If no source image is available, ask the user to attach one.
   - If multiple images are supplied, identify the primary source and the role of each supporting reference.
2. **Inspect the source.**
   - Identify the six source-image readings above.
   - Note any elements that must remain recognizable.
3. **Resolve intent.**
   - Infer intended use when possible: textile, wallpaper, wrapping paper, editorial surface, poster, or exploratory art.
   - Ask only when output format or fidelity materially changes the result.
4. **Choose the recipe.**
   - Select repeat structure, motif treatment, scale relationship, motif relationship, print character, palette, and mood.
   - For multiple subjects or interlocking motifs, read `references/motif-composition.md` and define a repeatable layered group before arranging the tile.
   - Define how each layered group connects to at least two neighbors through overlap, continuation, bridging motifs, or one shared directional current.
   - Prefer fewer strong moves over stacked effects.
5. **Compile the prompt.**
   - Use the four-paragraph Prompt Compiler.
   - Explicitly state source-image invariants.
6. **Generate.**
   - Use image editing when the source must remain closely recognizable.
   - Use the source as a reference when larger reinterpretation is desired.
7. **Test the repeat edges.**
   - Run:
     ```bash
     python scripts/test_pattern_edges.py <generated-image> \
       --preview <generated-image-stem>-repeat-preview.jpg \
       --grid 2 --json
     ```
   - Treat `pass` as technically tested, `caution` as concept-only, and `fail` as non-seamless.
   - Inspect the unmarked 2×2 preview at the central horizontal and vertical joins. The numeric test can detect color discontinuity; the preview reveals broken motifs and density bands.
8. **Inspect and refine once.**
   - Check recognition, repeat rhythm, flat block logic, palette restraint, edge behavior, craft texture, and finesse.
   - At every overlap, verify a clear front/middle/back decision and preserve the independent anatomy of each motif. Remove tangles, awkward tangencies, implausible attachments, and shapes that merge accidentally.
   - Inspect the whole field at thumbnail size. Reject isolated clusters, medallion-like islands, and repeated empty halos around units.
   - Reject coarse posterization: oversized jagged silhouettes, thick uniform key lines, large near-black fields, aggressive grunge, or every color fighting at equal intensity.
   - Reject over-rendering: dense petal striping, individually described root fibers, exhaustive leaf veins, feather-by-feather anatomy, stippled photographic shading, or micro-lines that collapse at thumbnail size.
   - Reject under-rendering: generic flat rosettes, oversized undifferentiated silhouettes, identical empty petals, vector-like color fills, or subjects reduced so far that their internal construction and source character disappear.
   - Test the imagined blocks: if a detail cannot be assigned clearly to the key block or one color block, remove or merge it. If an artisan would need to carve it as illustration rather than pattern, simplify it.
   - Preserve mid-scale richness through nested planes, alternating positive and negative cuts, varied contour rhythm, overlapping color blocks, and one localized tonal transition. Prefer these structural devices over either micro-texture or featureless flat fill.
   - Prefer a calm field with selective intricacy: slender lines, small internal patterning, subtle overlaps, and one or two surprising but controlled color notes.
   - If the result looks like a filtered photograph, generic vector clip art, or a tiled sticker sheet, tighten the transformation and regenerate once.
   - If the edge result is `caution` or `fail`, regenerate once with the failing axis named explicitly. Require every cropped motif, line, texture field, and background value leaving that edge to continue at the exact corresponding position on the opposite edge. Re-run the test.
   - Never repair a failed tile by blurring its outer border; this creates visible bands in repetition.
9. **Return the image, design recipe, and edge status.**

## Negative Constraints

Always avoid:

- a simple Photoshop filter applied to the photograph;
- photorealistic lighting, gradients that imply digital airbrushing, depth of field, or lens blur;
- generic vector icons, emoji-like motifs, sticker sheets, scrapbook collage, or stock pattern templates;
- overly simplified flat symbols, uniform cut-paper rosettes, and large unmodulated fills with no nested construction, contour rhythm, or selective interior articulation;
- perfectly smooth Bézier contours and mechanically identical repeats;
- dense all-over repetition with no hierarchy or breathing room unless explicitly requested;
- faux-Japanese text, invented seals, random calligraphy, geisha, pagodas, torii, or other cultural shorthand unrelated to the source;
- copying a specific Shin-Bijutsukai plate or reproducing a historical artist's composition;
- excessive wood grain, distress, misregistration, or paper damage that obscures the motif;
- AI-like micro-detail: uniformly dense petal striations, hairline root tangles, exhaustive veins, repeated pseudo-engraving, decorative noise, and texture that does not correspond to a plausible carved block;
- coarse linocut or screen-print poster styling when the requested reference calls for delicate color-woodblock finesse;
- uniformly thick outlines, blunt sawtooth abstractions, and large high-contrast slabs that overwhelm the subject's gesture;
- more than two dominant accent hues unless the source or user calls for a richer palette;
- product mockups unless the user requests one.

## Quality Gate

Before finalizing, verify:

- Does the result still contain the source image's defining visual identity?
- Was the source transformed into a motif system rather than merely stylized?
- Does the pattern contain hierarchy across scale, density, or overlap?
- If multiple motifs are present, do they form a designed relationship rather than separate filler icons?
- Are overlap points legible, varied, and structurally necessary?
- Does each real-world motif remain anatomically independent and believable beneath the overlap?
- Does visual movement continue between neighboring groups rather than restarting at every repeated unit?
- Are organic and geometric structures in productive tension?
- Do color regions read as separately printed blocks?
- Is the palette limited and intentional?
- Does the palette have a clear value hierarchy rather than equal-intensity color competition?
- Do line weight, internal pattern, and negative space feel delicate and intentional at close view?
- Could the design plausibly be separated into one key block and a small number of color blocks?
- Does each motif family use one primary detail system and at most one localized secondary system, with a clear detailed/moderate/quiet hierarchy?
- Are fine marks sparse enough to remain legible as carved rhythm rather than AI-generated texture?
- Do focal motifs retain enough mid-scale construction and color-block layering to feel sophisticated rather than generic or flat?
- Are carved contours and printing irregularities visible but controlled?
- Does the composition include deliberate open ground or rest intervals?
- Does the full frame read as a coherent pattern swatch at thumbnail size?
- Do opposite edges feel compatible for a visual repeat?
- Did `scripts/test_pattern_edges.py` return `pass`, and was the central join in its 2×2 preview visually clean?
- Does it avoid cultural clichés and direct copying?
- Was the final image actually generated?

## Output Format

Return:

1. **Generated pattern** — display the final raster image.
2. **Recipe** — repeat structure / motif treatment / scale relationship / palette / print character / fidelity.
3. **Interpretation** — one sentence explaining what was retained from the source.
4. **Final prompt** — include the exact prompt used when useful or requested.
5. **Edge test** — report pass, caution, or fail and disclose whether the image is production-seamless or concept-only.

Only use “seamless” or “production-ready tile” when the deterministic test passes and the tiled preview has no broken motifs, gutters, or density bands. Otherwise label the result as a pattern concept.
