# Riding saddle

A complete English saddle for Blender, as ridden in the 1700s and early 1800s, on a horse and on the ground.

![A saddle hanging as it would on a horse](images/on-a-horse.jpg)

- **27 separate pieces:** move, hide or replace any of them
- **Real straps:** they go round the bars, through the buckles and onto the tongues
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds
- **CC0:** free for anything, with no credit needed

## Quick start

The materials come from other repositories, so those folders have to sit beside this one. This gets everything, at the right versions:

```
git clone https://github.com/StoryUniverseStudio/asset-format
git clone https://github.com/StoryUniverseStudio/riding-saddle
python3 asset-format/asset_tool.py fetch riding-saddle
```

Then append one of these collections from the file you need:

| Collection | For | Faces at Hero | Standard | Background |
|---|---|---|---|---|
| Riding saddle, on a horse | Riding, or a saddle rack | 1,461,404 | 108,042 | 4,339 |
| Riding saddle, on the ground | Camps and stables | 1,351,054 | 99,550 | 4,135 |

| File | For |
|---|---|
| `Riding saddle - Hero.blend` | Close-ups |
| `Riding saddle - Standard.blend` | Normal shots |
| `Riding saddle - Background.blend` | Filling a scene |
| `Riding saddle.blend` | Changing the saddle |

Both collections are in the same place in each file, so append just the one you want. Move or turn it with its empty. Made and tested in Blender 5.3. Older versions haven't been tested.

![The saddle on the ground, with its girth thrown over the seat](images/on-the-ground.jpg)

## On a horse

There's no horse here, so the girth hangs round an imaginary one. The horse's head is towards +X, and its spine is 12.5 cm above the empty. The back is an average shape. For your own horse, you may have to move the straps or adjust its shape.

**For a blanket underneath,** append **Saddle blanket** from [Wool blanket](https://github.com/StoryUniverseStudio/wool-blanket) and put its empty in the same place. It isn't needed, and isn't included.

![The saddle on top of a striped blanket](images/with-blanket.jpg)

## Changing it

Open `Riding saddle.blend`, which keeps every modifier.

- **Age it** with **Edge wear**, **Dirt**, **Creases** and **Seed** on each piece. A different seed makes a second saddle look like its own.
- **Reshape a strap** by editing its curve.
- **Nothing follows anything else.** If you resize the saddle, change the sizes in `source/riding_saddle.py` and run the build script, which fits the straps again.

![Close-up of a stirrup strap and its buckle](images/close-up.jpg)

![The girth and its buckles, on the ground](images/girth.jpg)

## Where the design comes from

- **The saddle:** the English saddle was [the usual everyday saddle in Maryland and Virginia from about 1730](https://apps.jefpat.maryland.gov/diagnostic/EquestrianArtifacts/Saddles.aspx). The brass nails follow the same page.
- **The stirrups:** by the late 1700s they had [straighter sides and oval footplates](https://apps.jefpat.maryland.gov/diagnostic/EquestrianArtifacts/Stirrups.aspx).
- **What's estimated:** the sizes, the way the straps are arranged, and the canvas girth. It isn't a copy of a particular saddle.

## What it's made from

| Part | Repository |
|---|---|
| Seat, skirts, flaps and pads | [Saddle](https://github.com/StoryUniverseStudio/saddle), [Leather](https://github.com/StoryUniverseStudio/leather) and [Canvas](https://github.com/StoryUniverseStudio/canvas) |
| Straps and girth | [Leather strap](https://github.com/StoryUniverseStudio/leather-strap) |
| Buckles | [Metal buckle](https://github.com/StoryUniverseStudio/metal-buckle) and [Forged iron](https://github.com/StoryUniverseStudio/forged-iron) |
| Stirrups | [Metal stirrup](https://github.com/StoryUniverseStudio/metal-stirrup) and [Forged iron](https://github.com/StoryUniverseStudio/forged-iron) |
| Nails | [Metal fastener](https://github.com/StoryUniverseStudio/metal-fastener) and [Brass](https://github.com/StoryUniverseStudio/brass) |

## Getting the Hero file

`Riding saddle - Hero.blend` is 101 MB, so it's attached to the [release](https://github.com/StoryUniverseStudio/riding-saddle/releases) and doesn't come with a clone. Either:

- **Use the tool:** put [Asset format](https://github.com/StoryUniverseStudio/asset-format) beside this folder and run `python3 asset-format/asset_tool.py fetch riding-saddle`. It downloads the file and checks it.
- **Or by hand:** download `Riding.saddle.-.Hero.blend` from the release, rename it to `Riding saddle - Hero.blend`, and put it in this folder.

## Rebuilding it

`python3 asset-format/asset_tool.py fetch riding-saddle --build` gets everything needed. Then, from this folder, run:

```
blender -b --factory-startup --python-exit-code 1 -P source/build.py
```

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and exact versions of what this needs are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None are included. The linked materials are made from these, with their colours changed.

The leather texture is from [Poly Haven](https://polyhaven.com/), made by Rob Tuytel and released under CC0. No credit is required, but it's deserved.

| Used for | Texture | Original | Downloads used |
|---|---|---|---|
| Leather | Brown Leather | [Poly Haven](https://polyhaven.com/a/brown_leather) | 8K JPG: [colour](https://dl.polyhaven.org/file/ph-assets/Textures/jpg/8k/brown_leather/brown_leather_albedo_8k.jpg), [normal](https://dl.polyhaven.org/file/ph-assets/Textures/jpg/8k/brown_leather/brown_leather_nor_gl_8k.jpg), [roughness](https://dl.polyhaven.org/file/ph-assets/Textures/jpg/8k/brown_leather/brown_leather_rough_8k.jpg) |

See [Poly Haven's licence page](https://polyhaven.com/license) for their terms.

Others are from [ambientCG](https://ambientcg.com/), also under CC0:

| Used for | Texture | Original | Also listed at | Download used |
|---|---|---|---|---|
| Canvas | Fabric 066 | [ambientCG](https://ambientcg.com/a/Fabric066) | [CC0 Textures](https://cc0-textures.com/t/cc0t-fabric-066) | [8K JPG](https://ambientcg.com/get?file=Fabric066_8K-JPG.zip) |
| Iron | Metal 021 | [ambientCG](https://ambientcg.com/a/Metal021) | [CC0 Textures](https://cc0-textures.com/t/cc0t-metal-021) | [8K JPG](https://ambientcg.com/get?file=Metal021_8K-JPG.zip) |
| Brass | Metal 048 C | [ambientCG](https://ambientcg.com/a/Metal048C) | Not found there | [8K JPG](https://ambientcg.com/get?file=Metal048C_8K-JPG.zip) |

See [ambientCG's licence page](https://docs.ambientcg.com/license/) for their terms.

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the Blender Python scripts that generate the models and materials, chose the textures, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are ambientCG's work, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **1.0.0:** first version
