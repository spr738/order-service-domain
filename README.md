# Order lifecycle and invoice domain service

**Target role:** Backend Developer

A standalone portfolio exercise implementing order lifecycle and invoice domain service. The input in `demo.json` is synthetic. The implementation uses Python's standard library.

## Run

```bash
python project.py
python -m unittest -v
```

Provide your own JSON input using `python project.py path/to/input.json`. The demo file shows the expected shape. Output is printed as JSON.

## Method and scope

The calculation is implemented in `project.py`. Tests check known results from the example. Review input assumptions and validate against domain data before using the result in production.

## Evidence to add

Document the source and limitations of a real dataset, compare against a baseline and explain the decisions you made. No production deployment or measured business impact is claimed.

## Method and assumptions

The domain service computes order totals from a catalog and enforces create-to-ship transitions. State is in memory. Add persistence, concurrency control and an HTTP adapter for a deployed service.
