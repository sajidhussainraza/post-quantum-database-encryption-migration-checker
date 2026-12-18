# Checks

## Database crypto not inventoried

Key `db_crypto_inventoried`, severity critical, weight 20. Unknown TDE and column encryption cannot be migrated. Fix: Inventory algorithms, keys and encrypted columns.

## Key wrapping not PQC-ready

Key `key_wrapping_pqc_ready`, severity critical, weight 18. Classical key wrapping exposes every data key at once. Fix: Plan hybrid or ML-KEM key wrapping with your KMS.

## Backups not covered

Key `backup_encryption_covered`, severity high, weight 14. Backups outlive production keys and leak longest. Fix: Include backups and snapshots in migration scope.

## Client driver support unverified

Key `client_driver_support`, severity high, weight 12. Old drivers reject new TLS and key types silently. Fix: Verify driver and ORM support for PQC options.

## Archive re-encryption not planned

Key `archive_reencryption_planned`, severity high, weight 12. Cold archives stay harvest-now-decrypt-later targets. Fix: Plan re-encryption of long-retention archives.

## PQC performance not tested

Key `performance_tested`, severity medium, weight 10. Larger keys change handshake and storage costs. Fix: Benchmark hybrid modes under production load.

## Fallback policy not defined

Key `fallback_policy_defined`, severity medium, weight 8. Silent classical fallback removes the protection. Fix: Define and alert on classical-only fallback.

## Migration timeline not documented

Key `migration_timeline_documented`, severity low, weight 6. Undated database migration slips past retention risk. Fix: Document phases, owners and dates.
