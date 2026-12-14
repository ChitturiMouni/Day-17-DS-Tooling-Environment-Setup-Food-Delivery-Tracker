# Security notes
- Do not commit credentials, API keys, personal data, or production customer records.
- Use anonymized CSV files for local testing.
- Validate CSV columns, identifiers, numeric ranges, and category values before analysis.
- Keep dependencies updated and review dependency advisories before deployment.
- The demo writes generated/validated data only to the configured output directory.
- For production, add access controls, encrypted storage, retention rules, and audit logging.
