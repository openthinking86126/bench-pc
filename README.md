# Bench PC

I built a PC in Blender to get a camera down to the height of a motherboard pin. Ten short films follow the parts from an empty LGA1851 socket to the first turn of the fans. The labels follow the parts through 50 camera moves.

[Watch the build · 3:20](https://github.com/openthinking86126/bench-pc/releases/download/v1.0.0/Bench-PC.mp4) · [Follow the cables · 1:16](https://github.com/openthinking86126/bench-pc/releases/download/v1.0.0/Cables.mp4) · [Download the interactive guide](https://github.com/openthinking86126/bench-pc/releases/download/v1.0.0/Cable-Guide.zip)

![A blue front USB plug approaches the keyed header on a dark ASUS board. The callout identifies the missing contact.](proofs/usb.jpg)

At **0:52** in the cable film, one lead stays loose. The InWin 303C has a four-position 12 V RGB lead. The ROG Maximus Z890 Hero has 5 V addressable lighting headers. The front power switch has its own connection. See the [cable timeline](Wiring.md) and [hardware references](refs/parts.md).

## Explore the project

- **Watch** — Extract the [offline guide](https://github.com/openthinking86126/bench-pc/releases/download/v1.0.0/Cable-Guide.zip) and open `index.html`. Choose one of eleven numbered points on the board to jump to the corresponding shot. The guide works with the bundled cable film. Its full-build link opens the separate movie download.
- **Inspect** — Open [the motherboard](models/05-Z890-HERO.blend) or [the connector study](models/07-Headers.blend) in Blender. The isolated models have their own lighting and cameras.
- **Animate** — Open [the rig](src/Bench-PC.blend). Each of the ten timeline markers starts a 480-frame chapter. [The assembled computer](src/Desktop.blend) is a separate static scene.
- **Rebuild** — Start with the [build guide](docs/BUILD.md). The film renderer uses Apple Metal. The Blender scenes and transparent stills are useful independently of the Mac render pipeline.

## What's in the build

| Part | Blender scene | Still |
|---|---|---|
| 01 · Intel Core Ultra 9 285K | [Processor](models/01-Ultra-9-285K.blend) | [PNG](portraits/01-Ultra-9-285K.png) |
| 02 · Kingston FURY Beast DDR5, 2 × 32 GB | [Memory](models/02-FURY-Beast.blend) | [PNG](portraits/02-FURY-Beast.png) |
| 03 · Samsung 990 PRO 2 TB | [M.2 drive](models/03-990-PRO.blend) | [PNG](portraits/03-990-PRO.png) |
| 04 · Noctua NH-U12A | [Cooler](models/04-NH-U12A.blend) | [PNG](portraits/04-NH-U12A.png) |
| 05 · ASUS ROG Maximus Z890 Hero | [ATX board](models/05-Z890-HERO.blend) | [PNG](portraits/05-Z890-HERO.png) |
| 06 · Corsair RM1000x, 2024 | [Power supply](models/06-RM1000x.blend) | [PNG](portraits/06-RM1000x.png) |
| 07 · Keyed connectors | [Plugs and headers](models/07-Headers.blend) | [PNG](portraits/07-Headers.png) |
| 08 · GeForce RTX 4070 Founders Edition | [Graphics card](models/08-RTX-4070-FE.blend) | [PNG](portraits/08-RTX-4070-FE.png) |
| 09 · Noctua NF-A12x25 PWM | [Case fans](models/09-NF-A12x25.blend) | [PNG](portraits/09-NF-A12x25.png) |
| 10 · InWin 303C | [Open chassis](models/10-303C.blend) | [PNG](portraits/10-303C.png) |

![Ten original Blender studies of the hardware, including the exposed motherboard and matching cable ends.](Products.jpg)

## Working files

The [release](https://github.com/openthinking86126/bench-pc/releases/tag/v1.0.0) includes the two movies, the offline cable guide, the ten individual films with covers, clean cuts without graphics, audio stems and the model pack. The repository contains the editable scenes, source, references and rendered portraits. The original English cards and timing live in [series.py](src/series.py).

The build checks the travel of 22 plug ends and the placement of the camera labels. The cable paths, markings and hidden electronics are illustrative. No physical assembly or electrical test was performed. Use the manufacturers' documentation for a real build.

## Credits and license

By [Roller Dill](https://x.com/rollerdill). The mechanical assembly format was inspired by [this post by @alohaproxy](https://x.com/alohaproxy/status/2123030965777821985). All models, animation and sound were made for this project. Independent work with no manufacturer sponsorship.

The [MIT License](LICENSE) covers the code and documentation. The [asset license](licenses/ASSETS.md) covers the original models, animation, stills and audio under CC BY 4.0. Brands and marks belong to their respective owners.
