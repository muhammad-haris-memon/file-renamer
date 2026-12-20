# File Renamer

Batch-renames the files in a folder to clean, lowercase, hyphenated slugs (for example `My Photo (Final).PNG` becomes `my-photo-final.png`). It is a dry run by default and only prints the plan; pass `--apply` to actually rename. If two files would get the same name, later ones get a `-2`, `-3` suffix instead of overwriting.

A small, new open-source tool by Muhammad Haris. It uses only the Python
standard library, so there is nothing to install.

## How to run

```bash
python3 file_renamer.py <folder>          # dry run, prints the plan
python3 file_renamer.py <folder> --apply  # actually rename
```

## Example

```bash
python3 file_renamer.py ./my-files
```

## Tests

```bash
python3 -m unittest discover
```

## License

MIT — see [LICENSE](LICENSE).
