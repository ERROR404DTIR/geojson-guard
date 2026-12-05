# GeoJSON coordinate and feature checker

Checks Feature structure, duplicate feature IDs and longitude/latitude coordinate bounds.

## Run

```bash
python3 main.py map.geojson
```

Python 3.9+ is recommended. The tool uses only the Python standard library, works offline and reads source files without modifying them. Invalid input is reported on stderr with a non-zero exit status.

## Project layout

- `main.py` — command-line implementation
- `assets/flow.svg` — animated workflow graphic

## Scope

This utility focuses on the checks described above. It is not a replacement for the complete relevant format specification or a full conformance suite. Always keep an original copy of important source data.

## Development

Run the command against a representative fixture and verify both valid and intentionally malformed input before integrating it into automation. Contributions that add focused regression fixtures are welcome.

## License

MIT.
