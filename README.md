# GDSII-2-ASCII Dumper Utility

This is an utility for convert GDSII HEX stream data to readable ASCII format. GDSII is a data format used in semi-conductor mask layout.

### Installation

Install the command from GitHub with pipx:

```bash
pipx install git+https://github.com/mikaeloduh/gds2ascii.git
```

Or, install it from the source:

```bash
git clone https://github.com/mikaeloduh/gds2ascii.git
cd gds2ascii
pipx install .
```

### Usage

After installation, you can use the `gds2ascii` command:

```bash
gds2ascii <input.gds> <output.json>
```

You can also use it as a library:

```python
import gds2ascii

records = gds2ascii.convert("input.gds", "output.json")
```

### Development & Test

To run the tests, first install the development dependencies:

```bash
python3 -m pip install -e .
```

Then run the tests:

```bash
python3 -m unittest discover tests
```

### GDSII Format Reference

* https://boolean.klaasholwerda.nl/interface/bnf/gdsformat.html
* http://bitsavers.informatik.uni-stuttgart.de/pdf/calma/GDS_II_Stream_Format_Manual_6.0_Feb87.pdf
