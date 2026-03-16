# Which cell weighs the most?

Point this tool at an ipynb file before deciding whether to clear all its outputs.

```sh
python3 weight.py analysis.ipynb --top 5
```

The three columns are estimated JSON bytes, one-based position among all cells and output count. Only output sizes are printed. The tool reads JSON and never starts a kernel. Embedded images are measured as encoded text. The estimate omits pretty-printing and uses compact UTF-8 JSON, so the numbers will differ from file size.

Supports nbformat 4. Run `python3 -m unittest` to test ordering, Unicode and empty cells.
