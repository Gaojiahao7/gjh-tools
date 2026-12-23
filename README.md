# gjh-tools

Personal toolbox: small scripts I use for CAD work and network diagnostics.

## Tools

- `tools/node-latency-test.py` — measure real TCP connect latency for a list of
  `host:port` endpoints and print them ranked fastest-first. Useful for picking
  the best edge/CDN address for your own broadband instead of trusting a
  provider's default ordering.
- `tools/cad-font-fix.md` — notes on fixing missing SHX fonts in AutoCAD
  drawings (FONTALT, acad.fmp substitution rules, support search paths).

## Usage

```bash
python3 tools/node-latency-test.py nodes.txt
```

`nodes.txt` is one `host:port` per line. Results are sorted by median
connect time; unreachable endpoints are listed last.

## License

MIT
