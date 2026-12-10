# Procurement Bid Lot Coverage Analyzer

**GOVIND AI LABS — Govind Singh Kushwah**

Compare fictional tender lot quantities with proposed bid quantities and identify uncovered, partial or excess lots.

## Quick Start

Python 3.10+; standard library only.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Scope and Limitations

Quantity coverage only, not legal compliance or bid selection. Unknown lot identifiers and duplicates rejected. Quantities use integer units.

## Research Context and Attribution

- [webtruffle/government-tenders-rfps](https://github.com/webtruffle/government-tenders-rfps) — register #129, reported license: not reported; research reference only.
- [d4d0h/tenderradar](https://github.com/d4d0h/tenderradar) — register #137, reported license: not reported; research reference only.
- [S1attaro/BidBridge](https://github.com/S1attaro/BidBridge) — register #138, reported license: not reported; research reference only.

Independently written with AI assistance. No upstream source, assets, models or datasets copied or bundled. Upstream licenses remain unchanged. Original contribution: MIT, as authorized by the repository owner.

## Verification

10 local tests passed, including CLI demo and malformed input. See TEST_REPORT.txt. Remote GitHub CI not verified.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
