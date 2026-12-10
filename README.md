# UPSC ATLAS

A self-contained interactive UPSC study dashboard covering research findings, a question finder, study collections, and a source register.

## Rebuild the HTML file

The original HTML is about 8.2 MB. It is stored as 12 ordered UTF-8 text parts in `UPSC_ATLAS_PARTS/` so the source could be uploaded reliably.

Run from the repository root:

```bash
python assemble_upsc_atlas.py
```

The script joins all 12 parts and writes the original `UPSC_ATLAS.html` file. It checks the reconstructed file size before reporting success.

Then open `UPSC_ATLAS.html` in a browser.

## Files

- `UPSC_ATLAS_PARTS/part-001.txt` through `part-012.txt`: ordered source fragments.
- `assemble_upsc_atlas.py`: rebuilds the standalone HTML file.
