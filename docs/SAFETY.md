# Safety Model

PLF follows a deny-by-design model.

## Allowed

- inert strings;
- deterministic identifiers;
- base64 encoding as data transformation;
- synthetic process names;
- simulated ATT&CK techniques;
- fake IOCs;
- test telemetry;
- report generation.

## Explicitly out of scope

- real exploit chains;
- shellcode;
- malware;
- credential dumping;
- persistence;
- privilege escalation;
- destructive actions;
- lateral movement against real hosts;
- evasion intended to defeat production security controls.

## Why

The repository is designed to be publishable and useful for defensive engineering without becoming a ready-to-deploy offensive toolkit.
