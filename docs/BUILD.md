# Build and test

Run commands from the repository root. Start with the [release](https://github.com/openthinking86126/bench-pc/releases/tag/v1.0.0) if you just want to play the films or inspect the models. The three paths below can be used independently.

## 1. Open the Blender scenes

Blender 5.2.1 LTS was used for this build. Open `src/Bench-PC.blend` and scrub the timeline. The scene uses millimeters, 24 frames per second and ten chapter markers. Each chapter is 480 frames long. The first frame of chapter N is 1 + 480 × (N − 1). To inspect the fully assembled computer, open `src/Desktop.blend`.

Each file under `models/` has a Cycles camera, lights and an image output relative to the project. The board portrait is 2560 × 3200. The other portraits are 2400 × 1600. Use a different output directory if you want to keep the included images unchanged.

To reopen and inspect all 12 native files without running the renderer, use the following command with Blender on your PATH.

```sh
blender -b --factory-startup --python-exit-code 1 -P src/audit.py
```

## 2. Use the cable guide

For the standalone viewer, extract all of `Cable-Guide.zip` and open `index.html` in a recent browser. The map, stills and 76-second clip work locally. Click or tap any of the 11 markers or tab to the matching buttons. The map starts from a render of the actual board scene. Its marker locations come from the projected header coordinates.

For the repository version, place `Cables.mp4` and `Bench-PC.mp4` in the repository root. One way to fetch the two movies with GitHub CLI is

```sh
gh release download v1.0.0 --repo openthinking86126/bench-pc --pattern 'Cables.mp4' --pattern 'Bench-PC.mp4'
shasum -a 256 -c docs/movie-checksums.txt
```

The optional browser test needs Node.js 20 or newer and installed Google Chrome. The development build used Node.js 22.20.0. Run `npm ci` and then `npm test`. The test exercises mouse, keyboard and touch interaction in two viewport sizes.

## 3. Reproduce the films

The film pass is specific to macOS and Metal. The tested system used Apple M4 Pro, Blender 5.2.1, Apple Clang, Python 3.12.13, FFmpeg and ffprobe 8.1.1 with libx264 and AAC, and the system fonts Avenir Next and Andale Mono. The Python environment below is separate from Blender's embedded Python. Use a fresh checkout or disposable copy. Rebuilding replaces the generated files, including editable Blender scenes. Allow several GB of free space.

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
bash src/smoke.sh
```

The smoke test rebuilds the assembly and keyframes, compiles the renderer, generates the overlay and synthetic stems, checks the cable connections, and encodes and decodes a two-second example. Look for `proofs/transition-rel.mp4`, `proofs/transition-raw.mp4` and `proofs/revised.jpg`.

For the full sequence run `bash src/rebuild.sh`. It compiles and renders all chapters, exports the separate models and stills, verifies the files, packages the components and numbered cuts, and rebuilds the interactive guide. The raw image buffers, logs and large exports are ignored by Git.

### How the parts fit together

| Files | Responsibility |
|---|---|
| `model.py`, `library.py`, `headers.py`, `board.py` | Shared geometry, materials, board and keyed housings |
| `compute.py`, `air.py`, `ssd.py`, `chassis.py`, `fe.py` | Parts, fans, chassis and graphics card |
| `connect.py`, `motion.py` | Plug pairs, cable curves, shape keys, assembly timing and camera transforms |
| `series.py`, `titles.py`, `cameras.py` | Shot choices, English callouts, anchor points and cutaways |
| `bake.py`, `draw.mm`, `studio.metal` | Evaluated triangles, Metal shading and the editorial layer |
| `sound.py`, `film.py`, `reel.py`, `cables.py` | Procedural audio, two versions of each shot sequence, and the two compilations |
| `check.py`, `audit.py`, `clearance.py`, `contacts.py`, `verify.py` | Mesh sanity checks, saved scenes, approximate exclusion volumes, animation travel and decoded exports |
| `portraits.py`, `map-points.py`, `index.py` | Isolated models, board projection and viewer |

To change a label or camera, edit `src/series.py`. The last framing override for a shot takes precedence. Regenerate the relevant buffers with `bash src/prepare.sh` in a prepared build directory. For example, `python3 src/film.py 7` renders the front I/O chapter using the prepared geometry and stems.

The public mesh checker tests face data, material slots and finite bounds. The cable checks compare the motion of both ends to their intended header transforms. The clearance checks use selected volumes in the final pose. They do not test electrical connections, hidden routing or every possible collision. The model is an illustration. Use the actual product documentation when assembling hardware.
