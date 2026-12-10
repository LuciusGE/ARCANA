# logs/

Append-only run logs, one subfolder per stage: `acquisition/`, `processing/`,
`transcription/`.

Rules:

- **append-only**: a correction is a new entry, never an edit of an old one;
- **written before the act it describes**, then completed with the result
  (`acquisition/acquisition-log.csv` is the machine-readable form of the
  acquisition entries and is validated by CI);
- **no credentials, no private URLs, no personal data** — a log is committed and
  is therefore public forever;
- one file per run or per day, named `YYYY-MM-DD-<stage>-<object-id>.log`.

Empty as of 2026-12-10 beyond the acquisition log, because nothing was processed.
