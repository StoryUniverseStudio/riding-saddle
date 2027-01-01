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

Then link or append one of these collections:

| Collection | File | For |
|---|---|---|
| **Riding saddle, on a horse** | `Riding saddle, on a horse.blend` | Riding, or a saddle rack |
| **Riding saddle, on the ground** | `Riding saddle, on the ground.blend` | Camps and stables |

The files have no scripts inside. Move or turn a saddle with its empty. Made and tested in Blender 5.3. Older versions haven't been tested.

![The saddle on the ground, with its girth thrown over the seat](images/on-the-ground.jpg)

## On a horse

There's no horse here, so the girth hangs round an imaginary one. The horse's head is towards +X, and its spine is 12.5 cm above the empty. The back is an average shape. For your own horse, you may have to move the straps or adjust its shape.

**For a blanket underneath,** append **Saddle blanket** from [Wool blanket](https://github.com/StoryUniverseStudio/wool-blanket) and put its empty in the same place. It isn't needed, and isn't included.

![The saddle on top of a striped blanket](images/with-blanket.jpg)

## Changing it

Open one of the files. Every piece keeps its modifiers.

- **The files open at Standard detail,** which leaves out the stitching. For close-ups, set **Detail** to Hero on each piece, or build the ready-made Hero version.
- **Age it** with **Edge wear**, **Dirt**, **Creases** and **Seed** on each piece. A different seed makes a second saddle look like its own.
- **Reshape a strap** by editing its curve.
- **Some straps refit themselves.** The straps that hold the girth lie under the flaps, and on the ground the girth lies over the seat. They use [Lay on surface](https://github.com/StoryUniverseStudio/lay-on-surface), so they follow if the leather changes shape. Keep the saddle's pieces in the scene with them.
- **The rest stay where they are:** the stirrup straps, the buckles and everything on them. If you resize the saddle, move those yourself.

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
| Straps and girth | [Leather strap](https://github.com/StoryUniverseStudio/leather-strap) and [Lay on surface](https://github.com/StoryUniverseStudio/lay-on-surface) |
| Buckles | [Metal buckle](https://github.com/StoryUniverseStudio/metal-buckle) and [Forged iron](https://github.com/StoryUniverseStudio/forged-iron) |
| Stirrups | [Metal stirrup](https://github.com/StoryUniverseStudio/metal-stirrup) and [Forged iron](https://github.com/StoryUniverseStudio/forged-iron) |
| Nails | [Metal fastener](https://github.com/StoryUniverseStudio/metal-fastener) and [Brass](https://github.com/StoryUniverseStudio/brass) |

## Rebuilding it

You only need this if you change the design. Each position is described in its own file, such as `Riding saddle, on a horse.json`, which lists the parts, their settings and where each piece goes. There are no scripts here. The shared compiler in [asset-format](https://github.com/StoryUniverseStudio/asset-format) builds the Blender files from them:

```
python3 asset-format/asset_tool.py fetch riding-saddle --build
blender -b --factory-startup --python-exit-code 1 -P asset-format/compile.py -- "riding-saddle/Riding saddle, on a horse.json" --make adjustable
blender -b --factory-startup --python-exit-code 1 -P asset-format/compile.py -- "riding-saddle/Riding saddle, on the ground.json" --make adjustable
```

## Ready-made versions

These are plain meshes that can't be adjusted, for finished scenes. They aren't stored here. Build one with `--make`, such as `--make "Riding saddle, on a horse:Standard"`, or leave out `--make` to build everything.

| Level | For | Faces on a horse | On the ground |
|---|---|---|---|
| Hero | Close-ups | 1,461,648 | 1,347,454 |
| Standard | Normal shots | 108,074 | 99,270 |
| Background | Filling a scene | 4,339 | 4,115 |

How recipes work is explained in [RECIPES.md](https://github.com/StoryUniverseStudio/asset-format/blob/v1.6.2/RECIPES.md).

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

- **What the AI did:** wrote the recipes, and the scripts behind the models and materials, chose the textures, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are the work of Rob Tuytel and ambientCG, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **2.0.3:** rebuilt with the newest version of every part, including Leather 1.1.0. Fixes the straps, whose saved settings were mixed up by Leather strap 1.4.0: some lost their holes or had the wrong ends, and all opened at Hero detail. They look as they did before that update
- **2.0.2:** its file list names the newest version of every part, and its recipe passes the new check on moving parts. It looks and works the same as before
- **2.0.1:** the thumbnail shows the stitching again, and the readme says how to see it. The saddles are the same as in 2.0.0
- **2.0.0:** now built from recipes, one for each position, instead of its own scripts. Each position is now in its own file. The girth and its straps now lie on the leather, so the girth follows the seat more closely, and its straps no longer sink into the pads. Everything else looks the same. Ready-made files are no longer stored here, because the recipes can build them. The old files and scripts are in version 1.0.0
- **1.0.0:** first version
