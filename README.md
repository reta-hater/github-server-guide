# Server Wiki

Static GitHub Pages site. Push this folder to a repo, then Settings > Pages > Deploy from a branch > main, / (root).

- Put screenshots in `assets/img/` (chunkloader.png, elevator.png, me-network.png, me-patterns.png, me-providers.png, me-subnet.png, me-port.png, potion-brewing.png). Empty slots show a placeholder until the file exists.
- Enchants, multiblocks and potion data live at the top of `tools/build.py`. Edit it and run `python3 tools/build.py` to regenerate every page.
- Change the site name with `SITE` in `tools/build.py`.
