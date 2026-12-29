# Riding saddle: notes for AI agents

An English saddle in two positions, put together from other repositories. `README.md` explains it to people. This file covers what you need to use or change it.

## Files

| File | What it is |
|---|---|
| `Riding saddle - *.blend` | Both positions as plain meshes, at each detail level. Materials are linked |
| `Riding saddle.blend` | The same, with every modifier and curve kept |
| `source/riding_saddle.py` | Where every strap, buckle, stirrup and nail goes. **This is the master** |
| `source/build.py` | Rebuilds every `.blend` here |
| `asset.json` | The version, and which other repositories this needs, at the exact versions used. [Format](https://github.com/StoryUniverseStudio/asset-format) |

**`Riding saddle - Hero.blend` isn't in git.** It's attached to the GitHub release, and `release_files` in `asset.json` has its size and checksum. Run `asset_tool.py fetch` from [Asset format](https://github.com/StoryUniverseStudio/asset-format) to get it. If you rebuild it, update both and attach that exact file, because a rebuilt file never has the same checksum.

## Use it from Python

```python
import bpy

with bpy.data.libraries.load("Riding saddle - Standard.blend", link=False) as (src, dst):
    dst.collections = ["Riding saddle, on the ground"]
bpy.context.scene.collection.children.link(dst.collections[0])
bpy.data.objects["Riding saddle, on the ground"].location = (0, 1, 0)
```

- **Keep the folders** listed under `open` in `asset.json` beside this one, or it has no materials.

## What to rely on

- **Collections:** `Riding saddle, on a horse` and `Riding saddle, on the ground`.
- **Origin:** each has an empty with the same name. Every piece is its child. On the ground, the empty is at ground level. On a horse, the spine is 0.1248 m above it, and the stirrups are about 0.7 m below.
- **Direction:** the horse's head is towards +X, and its left side is +Y.
- **Objects:** `<collection>, <piece>`. The pieces are `seat`, `skirts`, `flaps`, `pads` and `girth`, then for `left` and `right`: `stirrup strap`, `stirrup buckle`, `stirrup`, `nail` 1 and 2, and `girth strap`, `girth loop` and `girth buckle`, each `front` and `back`. For example, `Riding saddle, on a horse, girth buckle, left front`.
- **Nothing is automatic between pieces.** There are no drivers, constraints or physics.
- **UVs:** `UVMap`, where 1 unit is 1 metre.

## Known traps

- **Both positions are at the origin** in every file. Append one collection, not the whole file.
- **Straps are fitted to the Hero saddle.** At Background they may sit a few millimetres off.
- **The ground position is for flat ground.**
- **`EYE` in `riding_saddle.py`** is the height of the stirrup's eye at its default sizes. Change it if the stirrup changes.

## Change it

1. Edit `source/riding_saddle.py`. Sizes are at the top.
2. Get every repository it needs with `asset_tool.py fetch riding-saddle --build`.
3. Run `blender -b --factory-startup --python-exit-code 1 -P source/build.py`. It stops if any surface has gaps.
4. Render both positions. Look closely at the buckles, the stirrup eyes and where the stirrups pass the girth.
5. Keep collection names, object names and origins the same, because other scenes depend on them. If one has to change, make it a new major version.

## Rules for changes

- Keep everything CC0. Only add textures or models that are CC0 themselves, and link each one in the readme.
- Say in the readme that AI was used, and name the model.
- Don't put personal details, private project names or folder paths in any file. Blender writes your folder path into every `.blend` it saves, so search the uncompressed file for it before committing.
- Keep each file under 100 MB, which is GitHub's limit.
- Add a line to **Versions** in the readme, change `version` in `asset.json`, and tag the release to match.
- Keep the rest of `asset.json` true. After a rebuild, set each dependency to the version you built with. If you add or remove a texture, change `sources`.
