# Bloomberg Field Mapping

## Access mode

APPROVED_SAMPLE

Source: data/sample/bloomberg_reference_sample.json
Reference: labs/10_BLOOMBERG_INSTRUCTOR_REFERENCE.md (instructor starter repository, not copied into this team repository)
Live connectivity: not demonstrated

## Market instruments

| Role | Canonical ticker | Bloomberg identifier |
|---|---|---|
| Instrument | AAPL | AAPL US Equity |
| Benchmark | SP500 | SPX Index |

## Field mapping

| MarketPulse field | Source field or mapping | Status / notes |
|-------------------|-------------------------|----------------|
| date   | observation_date    | "YYYY-MM-DD" string, kept as str |
| ticker | application mapping | AAPL US Equity -> AAPL, SPX Index -> SP500 (from canonical_ticker) |
| open   | open_value          | convert to float |
| high   | high_value          | convert to float |
| low    | low_value           | convert to float |
| close  | close_value         | convert to float |
| volume | volume_value        | convert to int; always 0 for SPX Index (an index has no traded volume) |

Instrument input inspected (AAPL US Equity, APPROVED_SAMPLE):
- series with provider_identifier = "AAPL US Equity" and canonical_ticker = "AAPL"
- 21 daily observations, 2026-09-01 to 2026-09-30, no missing value

Note: observation_date, open_value, high_value, low_value, close_value and volume_value are teaching wrapper keys from the approved sample. They are not Bloomberg LIVE field mnemonics.

## TD10 handoff

- Access mode: APPROVED_SAMPLE
- Instrument identifier: AAPL US Equity → canonical ticker AAPL
- Benchmark identifier: SPX Index → canonical ticker SP500
- Date representation: string `YYYY-MM-DD`, no conversion needed
- Input structure: JSON object, list `series`, each with a list `observations`
- Missing fields: none
- Special normalization notes:
  - select the series by `provider_identifier`;
  - check that the series `canonical_ticker` matches the requested ticker;
  - convert `open/high/low/close` to `float` and `volume` to `int`;
  - benchmark volume is `0` (an index has no traded volume): keep it, do not use it in analytics;
  - both series share the same 21 dates, but `align_series()` must still be used.
- Expected canonical reference: `data/sample/bloomberg_reference_expected.json`
  (42 rows: 21 AAPL followed by 21 SP500)
