<p align="center">
  <img src="assets/banner.svg" alt="Post Quantum Database Encryption Migration Checker banner" width="1280">
</p>

<h1 align="center">Post Quantum Database Encryption Migration Checker</h1>

<p align="center"><strong>Assess declared database encryption estates for post-quantum migration: algorithm inventory, key wrapping, backup encryption, client support and archive re-encryption. Dependency-free Python CLI.</strong></p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green.svg" alt="License: MIT"></a>
  <img src="https://img.shields.io/badge/python-3.10%2B-blue.svg" alt="Python 3.10 or newer">
  <img src="https://img.shields.io/badge/dependencies-none-brightgreen.svg" alt="No dependencies">
</p>

## Why this exists

Databases hold the longest-lived secrets. Migrate them first. This tool turns a declared database estate posture into a scored,
ranked fix list a reviewer can gate in CI, instead of a spreadsheet nobody
re-reads. Domain: quantum cryptography.

> Only assess systems you own or have permission to assess. This tool only
> reads a JSON file you declare: it never connects to a live system, probes
> a host, or touches the network, and has no network code at all. All
> shipped samples are synthetic.

## Quick start

```bash
python3 post_quantum_database_encryption_migration_checker.py examples/sample-hardened.json
python3 post_quantum_database_encryption_migration_checker.py examples/sample-exposed.json --format json
python3 post_quantum_database_encryption_migration_checker.py examples/sample-critical.json --format csv --output report.csv
python3 post_quantum_database_encryption_migration_checker.py examples/sample-exposed.json --fail-below 75
```

Exit codes: 0 on success, 1 when `--fail-below` trips, 2 on usage, file or
validation errors. Expected outputs for every sample are shipped beside the
inputs in `examples/` as `-output.txt`, `-output.json` and `-output.csv`.

## Input format

```json
{
  "organization": "Example Organization",
  "database_estates": [
    {"id": "database-estate-1", "criticality": "critical",
     "db_crypto_inventoried": true, "key_wrapping_pqc_ready": false}
  ]
}
```

Each database estate declares the controls below as true/false (missing counts
as false). `criticality` is one of critical, high, medium, low and weights
that item in the overall score.

## Checks

| Key | Severity | Weight | Finding when absent |
|---|---|---:|---|
| `db_crypto_inventoried` | critical | 20 | Database crypto not inventoried |
| `key_wrapping_pqc_ready` | critical | 18 | Key wrapping not PQC-ready |
| `backup_encryption_covered` | high | 14 | Backups not covered |
| `client_driver_support` | high | 12 | Client driver support unverified |
| `archive_reencryption_planned` | high | 12 | Archive re-encryption not planned |
| `performance_tested` | medium | 10 | PQC performance not tested |
| `fallback_policy_defined` | medium | 8 | Fallback policy not defined |
| `migration_timeline_documented` | low | 6 | Migration timeline not documented |

## Scoring

Per item: earned weight / 100. Overall: criticality-weighted average.
Grades A (90+) to F (below 40); verdicts HARDENED, SUPERVISED, EXPOSED,
UNGUARDED, CRITICAL. See `docs/scoring.md`.

## Tests

```bash
python3 -m unittest discover -s tests
```

## Author

Sajid Hussain Raza, Co-founder and Director, Cyber Legends, Lahore.
https://cyberlegends.org

## License

MIT. See `LICENSE`.
