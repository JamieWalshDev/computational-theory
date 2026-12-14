# Computational Theory: SHA-256 from Scratch

Implementation of SHA-256 in Python following FIPS 180-4.

## Installation

Clone the repo, then install dependencies with [pip](https://pip.pypa.io/en/stable/):

```bash
git clone https://github.com/JamieWalshDev/computational-theory.git
cd computational-theory
pip install -r requirements.txt
```

The scripts in `roughwork/` that made the graphics in `img/` also need Matplotlib (`pip install matplotlib`), but the notebook itself does not.

## Usage

```bash
jupyter notebook problems.ipynb
```

## Project structure

```
├── problems.ipynb       <- Main notebook containing all six problems
├── img/                 <- Graphics shown in the notebook
├── roughwork/           <- Linter, timing tests and the scripts that make the graphics
├── AGENTS.md            <- AI usage guidelines for this assessment
├── requirements.txt     <- Python dependencies
└── README.md
```

## Contributing

Progress on each problem is tracked via [GitHub Issues](https://github.com/JamieWalshDev/computational-theory/issues), one issue per problem, commented on as work progresses and closed once complete.

Commits follow the format `P<n>: Commit message (#issue)`, referencing the problem and the issue. The graphics work uses `P8`, and changes that are not tied to one problem use `Repo:` or `Review:` instead.

The graphics (issue [#9](https://github.com/JamieWalshDev/computational-theory/issues/9)) are developed on the [`graphics` branch](https://github.com/JamieWalshDev/computational-theory/tree/graphics), where their individual commits can be seen.

### Code style

`problems.ipynb` is checked for basic PEP 8 issues (line length, trailing whitespace, comma spacing) via a script at `roughwork/list_notebook.py`, which does linting from scratch.

A git pre-commit hook runs this check automatically and blocks any commit that introduces a violation.

If the script can auto-fix an issue, it will attempt to do so. However, line length will not be auto-fixed, as it must be done manually at the contributor's discretion. In such cases the offending lines can be seen in the terminal output.

The script can also be run manually, outside of a commit:

```bash
python roughwork/list_notebook.py          # check only
python roughwork/list_notebook.py --fix    # auto-fixes what it safely can
```
