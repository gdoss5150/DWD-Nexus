# DWD Nexus

**Dough Pour Down Productions** builds creative tools for people who work from a phone. Gabriel Doss maintains this directory and the [DRIP Visualizer](https://github.com/gdoss5150/dwd-drip-visualizer6.3).

## Start with a record cover

1. Open [DRIP Visualizer](https://github.com/gdoss5150/dwd-drip-visualizer6.3) and download **Drip-Visualizer.html**.
2. Open the file in a browser. Choose a visual mode, lock a character and select a scene.
3. Choose **3-shot set**. Copy the cover, portrait or wide shot into your image tool. DRIP produces text and works offline.

[View the studio interface](https://github.com/gdoss5150/dwd-drip-visualizer6.3/blob/DwD-Visualizer/docs/studio.jpg)

## Project directory

A link opens a public repository. Entries without a link describe work in development. A public repository can have restrictions on reuse. Check the license in each project.

<!-- directory -->

| Project | Stage | What it does |
| --- | --- | --- |
| [DRIP Studio](https://github.com/gdoss5150/dwd-drip-visualizer6.3) | Available | Build a cover, portrait and wide-shot prompt from the same character and scene. Use the standalone HTML file offline. |
| Doughjo Reborn | Design | A proposed mobile workspace for collaborating with multiple models and resuming interrupted work. |
| Ghostwriter | Prototype | A songwriting workspace for drafting verses and organizing saved lyrics. |
| Developer Hub | Prototype | Experimenting with filters and shortlists for developer opportunities. Listings are sample data. |
| Research Lab | Design | A proposed home for reproducible experiments, methods and limitations. |
| [SDKs and UI](https://github.com/gdoss5150/Dwd-Visualizer-) | Prototype | The linked Python generator is an earlier prompt engine. Shared interface components are under evaluation. |
| Living Brain | Design | A proposed way to carry project decisions and exact artifact versions across model changes, subject to permissions. |
| [Scene builder](https://github.com/gdoss5150/EMERGENT) | Legacy | A separate React visualizer with lens, wheel and wardrobe controls. Use DRIP Studio for the current offline experience. |
| [DeFooocus](https://github.com/gdoss5150/DeFooocus) | Separate fork | An upstream-derived image interface with its own dependencies and GPLv3 license. Review dependency risks before running it. |

<!-- /directory -->

## Contribute from a phone

Try DRIP with a made-up scene. If a button is hard to reach or a prompt loses a detail, report the exact steps, browser, screen size and expected result in [DRIP issues](https://github.com/gdoss5150/dwd-drip-visualizer6.3/issues). Keep private prompts and account details out of screenshots.

For a directory correction, change `projects.json` and run the following with Python 3.10 or later. No packages or credentials are needed.

```sh
python3 scripts/directory.py --write
python3 scripts/directory.py
python3 -m unittest discover -s tests
```

[Architecture](docs/ARCHITECTURE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Changelog](CHANGELOG.md)

Nexus contains the directory and its checks. No license has been selected for this repository. Linked projects retain their own terms.
