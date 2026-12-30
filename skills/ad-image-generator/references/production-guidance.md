# Production guidance

Take reference limits, sizes, editing behavior, and cost from the tool's current documentation; they change often.

## Choosing a model

Model notes as of December 2026. Prefer a model the user already has.

- **Words drawn in the scene, dense text, interface:** GPT Image 2 and later render lettering most reliably, such as print on a ticket, a slate, or a whiteboard. Give prompts as labelled lines (Image, Composition, Text, Avoid).
- **Photographs of places and people:** Nano Banana 3 is the first choice. In a December 2026 side-by-side of two [on location](#on-location) prompts, its pictures read most like real photographs, with FLUX 3 close behind on the one it drew; GPT Image 2.6 drew the same scenes sharper and glossier.
- **Several reference images:** Nano Banana Pro and Seedream handle them well. Give prompts as a narrative paragraph. Limits run from about 4 to 14 images depending on model.

## Drafts

Draw drafts in the shape of the tallest placement in the brief and at a small size, such as 864x1536 for 9:16, or the nearest portrait size the model supports, at a fast setting that still renders any scene words legibly. Write every draft its own prompt: one prompt run several times returns near copies. Give products plain, unprinted labels, described in words; the final draws the real label from the package photo. With no package photo, make a [stand-in](#stand-ins) first. A typographic concept's draft is its HTML layout over a quick plate.

## Writing the prompt

A photograph of a place or a person follows [on location](#on-location). For any other picture, write these parts in this order:

1. **The twist,** in one or two sentences: the striking thing the viewer sees, named as a visible relationship, such as tangled lines resolving into one path, never as "a shape suggesting clarity".
2. **Materials and textures, the light and what it comes from, the camera, and the mood.**
3. **Color by register:** restrained and true to life for a photo meant to pass as real life, the brand's color at full strength for a bold world or a stylized idea.
4. **Layout as zones that serve the type plan:** "the subject stands in the middle band with open space behind it for one giant word; the scene continues to every edge." Coordinates produce a rigid, templated picture, and emptying a third of the frame beside the subject produces the same ad every time.

**End the prompt for any picture without drawn words,** on location included, with "The image contains no words, letters, logos, or interface elements.", or, when a reference carries a printed label, "Apart from the label reproduced from reference 2, the image contains no words, letters, logos, or interface elements." A prompt with drawn words ends as [the text contract](#the-text-contract) says.

**For 9:16,** name what fills the top and bottom bands: objects from the subject's world, such as ingredients, props, or more shelves, which the interface may cover. A type poster carries a picture into them, such as the product's world or the brand's device drawn large. A plain tabletop, sweep, wall, sheet of paper, or reflection is empty ground however it is lit. State the safe zone as plain proportions, such as "the bottle's base sits clearly above the lower third".

**For the subject's size,** give the positions of its top and its base and its width as a share of the frame, then measure where the draft landed: in a tall frame, models set the subject a tenth to a quarter lower than asked, or draw it larger so its base lands low. Fix one that sits low or small in a [paste-up](paste-ups.md), since asking for it larger in words rarely grows it. Keep one that came out larger, as [typesetting](typesetting.md#fit-the-final-to-each-placement) says.

## On location

Write the prompt as a description of a photograph somebody took, in these parts and this order:

1. **When, where, and from where.** The kind of place, the time of day, and where the photographer stood: "A photograph taken around noon in the yard behind a family rug-cleaning shop, by someone standing on a stepladder and looking almost straight down."
2. **The job under way and the one thing nobody would have guessed,** with the share of the frame it fills: "She pushes a wide squeegee across an enormous soaked rug, driving brown water ahead of her and leaving one clean stripe of crimson down the middle. The rug runs off three edges."
3. **The light the place has.** Name each fixture, window, or patch of sky and the color it gives. Color comes from things in the room.
4. **Four or five things that live there,** named one by one, worn or mismatched, in focus enough to recognize.
5. **What is slightly off,** as in any handheld photograph: a tilt of a degree or two, an arm cut by the edge, a stain, a person looking at somebody else.
6. **Where the words will go,** as a thing in the place with an even tone, such as an apron, a wall, a wet floor, or a tabletop.

Choose the place from this brief's buyers, and give each ad in a set a different trade, time of day, and distance from the camera.

## The text contract

Use it whenever the model draws words in the scene:

1. Quote each line exactly, numbered, with its position and color.
2. Give each line's size as a share of the frame: a large line by the width it spans, such as "the longer line spans about 85% of the image width", and small lines by letter height, such as "letters about 2.8% of the image width tall". Name the brand's typeface and describe its look, such as "a heavy grotesk like Clash Grotesk Bold, tight line spacing", since the model approximates it.
3. Spell a wordmark letter by letter when the model must draw it, or leave its area clear for compositing.
4. End with: "Render every quoted line exactly once. No other text, badges, ratings, logos, or interface elements."

Draw short lines in the scene, a few words each. Set a price, a name, or a longer line in HTML in the object's perspective, as [typesetting](typesetting.md#type-plans-in-html) says.

## Products and exact assets

Inspect each supplied asset and give it a role in the prompt: exact product or package, exact brand mark, person identity, style reference, or loose scene reference. A style reference never licenses copying a competitor's ad; see [reference ads](reference-ads.md).

- **A product:** describe it in one consistent sentence and let its package photo carry its shape and label: label text transcribed into the prompt invites the model to redraw it. Correct what differs from the photo with the tool's masked edit and the photo attached, or by laying the original label onto the drawn product with its shading kept, so the scene's light still falls across it. A whole cutout of the package photo carries the photo's own light into the scene and reads as pasted in.
- **A logo, an interface, or an approved person** is placed from the original file. Ask the picture for clear, correctly lit space where it will go, then match perspective, light, scale, and contact shadow.
- **Other products in the scene,** such as the rest of a fridge or pantry, get plain generic labels: a color, a simple shape, or print too small to read, never a readable name or a real brand's look. Rows of bare, unlabeled packages read as generated.
- **Surfaces a model fills with false detail,** such as package backs, ingredient lists, and dashboard numbers, stay out of view or under approved assets.

## Stand-ins

With no package photo, render one stand-in packshot at full quality before the drafts, with its label text spelled out in the prompt. Attach it to drafts for shape and color only while their labels stay plain, and use its cutout in typographic drafts. Put a visible STAND-IN label with `scripts/stamp_standin.py` on every draft and export that uses it. Render stand-in proof photos at the shape the layout uses them, and swap in a photo of the real product before launch.

## Prompt-only handoff

Deliver one paste-ready prompt per concept and placement, clear of the typeset words and with its typesetting layout file, using the text contract for any scene words. Each prompt stands alone in a fresh chat: the picture, materials, light, camera, composition with its type area, brand treatment, and reference roles. Add an ordered list of required attachments, marking any file that was described but not inspected.

## When a render fails

Name the failing element before retrying, and match the repair to it:

- **The subject is right and its place or size is off:** move it as [typesetting](typesetting.md#fit-the-final-to-each-placement) says.
- **A color, a material, or a prop is wrong:** make a focused edit from the last good picture. Edits drift on hands, poses, gaze, and faces, further with each pass, so draw the scene again when a body has to move.
- **The subject or its composition is wrong:** draw it again with the whole prompt rewritten, not with fixes added at the end.
- **The tool cannot produce an accurate file:** say what it could not do and deliver the usable base image or prompt package.
