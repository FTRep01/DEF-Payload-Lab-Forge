# Design Notes

The core abstraction is a **Payload Artifact**, not an executable payload.

A case defines intent. A generator turns that intent into a deterministic marker. The telemetry layer records the marker. Detection consumes normalized events. Correlation identifies relationships. Risk scoring makes the result explainable.

This separation enables unit testing at every stage and makes it possible to replace the detector without changing the generators.

## Reproducibility

Each case contains a numeric seed. Given the same case and generator version, the output is deterministic.

## Evidence integrity

The runner writes SHA-256 hashes for all output files. This is useful when teaching evidence handling and reproducible incident reports.
