# Block item icons (2026-12-10)

The 21 placeable blocks and feasts whose inventory icon used to be a 64x64 render of their 3D model
(`tools/icons_from_models.py --hires`): smooth, half-transparent edges and hundreds of colours, unlike every other
16x16 icon of the pack. They were drawn again as 16x16 Minecraft item icons.

- Made with Retro Diffusion (MCP, style `rd_craft__item`, 16x16, background removed), each with the old model render
  as its reference image so the shape stays the same; two takes each, the better one kept. The Fishing Lantern and the
  Tackle Rack were generated a second time (the first prompts drew an iron lantern and no rods).
- These files are the pictures as generated; `textures/items/kfv_<name>.png` are the same, and their MER and normal
  maps come from `tools/pbr.py`.
- `icons_from_models.py --hires` would bring back the 64x64 renders: do not run it for these names.
- The guidebook pictures (`textures/ui/kfv_book/`) are still the model renders.
