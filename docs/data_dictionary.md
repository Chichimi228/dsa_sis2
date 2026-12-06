Table `earthquakes` in `data/output.db`.

| Column | Type | Description |
|---|---|---|
| id | TEXT (PK) | USGS event id |
| time | TEXT | event time, UTC |
| date | TEXT | event date (YYYY-MM-DD) |
| mag | REAL | magnitude |
| mag_type | TEXT | magnitude type (ml, md, mb, mww...) |
| place | TEXT | location description |
| region | TEXT | region taken from place |
| depth | REAL | depth, km |
| depth_class | TEXT | shallow (<70), intermediate (70-300), deep (>300) |
| latitude | REAL | latitude |
| longitude | REAL | longitude |
| status | TEXT | automatic / reviewed / deleted |
| type | TEXT | event type (earthquake, quarry blast...) |
| alert | TEXT | PAGER alert level, "none" if missing |
| felt | INTEGER | number of "felt" reports, 0 if missing |
| sig | INTEGER | significance (0-1000+) |
| tsunami | INTEGER | 1 if tsunami flag |
| net | TEXT | seismic network |
| energy | REAL | energy in joules, log10(E) = 1.5*mag + 4.8 |
