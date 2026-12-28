# Project ATLAS

How much of a designed world can we infer from the original microtiles and their placements? ATLAS studies recurring objects, spatial relationships and architectural grammar. The first corpus is the Amiga version of Dogs of War. The repository contains code, methods and aggregate measurements. It contains no disks, tiles or playable levels.

## Run locally

Import your own supported Dogs of War disk in [Amiga Assets Workbench](https://github.com/guillaume7/amiga-assets-workbench) first. Clone these repositories into sibling directories named `project-atlas` and `amiga-assets-workbench`. Use Python 3.11+ from this repository's root.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m atlas
```

Open [the local inspector](http://127.0.0.1:8138/). Change the source with `--source /path/to/collection/dogs-of-war`. For offline analysis use `python -m atlas --build-only`. Run synthetic tests with `python -m unittest discover -s tests`. The source directory is read-only to the analysis. Detailed results and the contact sheet stay in the ignored `.local/` directory. Keep these private.

[Research index](RESEARCH.md) · [Evidence and coordinates](DATASET.md) · [Methods](EXPERIMENTS.md) · [Reconstruction benchmark](EVALUATION.md) · [Portable research skill](skills/tile-atlas/SKILL.md)
