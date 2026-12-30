# Riding saddle: notes for AI agents

An English saddle in two positions, put together from other repositories. `README.md` explains it to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. If `asset-format` is beside this folder, it's `../asset-format/AGENT_GUIDE.md`. This file covers only what is special about this one.

## Files

| File | What it is |
|---|---|
| `<collection>.json` | One recipe for each position: every setting, part and place. **These are the masters** |
| `<collection>.blend` | The adjustable assemblies, built from the recipes. Don't edit them by hand |
| `asset.json` | The version, and which other repositories it needs |

## What to rely on

- **Collections:** `Riding saddle, on a horse` and `Riding saddle, on the ground`, each in its own file.
- **Origin:** an empty with the collection's name. On the ground, it's at ground level. On a horse, the spine is 0.1248 m above it, and the stirrups are about 0.7 m below.
- **Direction:** the horse's head is towards +X, and its left side is +Y.
- **Objects:** `<collection>, <piece>`. The pieces are `seat`, `skirts`, `flaps`, `pads` and `girth`, then for `left` and `right`: `stirrup strap`, `stirrup buckle`, `stirrup`, `nail` 1 and 2, and `girth strap`, `girth loop` and `girth buckle`, each `front` and `back`. For example, `Riding saddle, on a horse, girth buckle, left front`.
- **Laid straps:** the girth straps lie on the flaps. On the ground, the girth lies on everything in the collection `under the girth`. They read those pieces, so keep them in the scene. They refit at each detail level.
- **Drawn straps:** the stirrup straps, girth loops, everything from just above a girth buckle to the strap's tip, and the girth when it's on a horse. They were fitted to the Hero saddle, so at Background they may sit a few millimetres off.
- **UVs:** `UVMap`, where 1 unit is 1 metre.

## Known traps

- **The ground position is for flat ground.**
- **Lay the girth straps on the flaps only.** With the pads added, there's too little room, and the straps are pushed into the pads.
- **Keep enough points where a flap bends.** With only a few, a straight stretch cuts through the flap and comes out on top.
- **Buckles don't move with their straps.** If you move one, move its loop, and the drawn end of the strap through it.
- **Ready-made versions aren't stored here.** Build them with `--make`, and don't commit them.

## Change it

Edit the recipes, then follow the shared guide. Look closely at the buckles, the stirrup eyes and where the stirrups pass the girth, in both positions.
