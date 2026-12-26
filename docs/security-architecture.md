# Cyber & Data Security Architecture

## Threat Model (High Level)

- API key compromise → unauthorized trading or (worse) withdrawals
- Supply-chain / dependency compromise
- Prompt injection or agent tool misuse (if LLMs are used)
- Network interception or man-in-the-middle
- Insider or misconfiguration leading to excessive permissions
- Loss of audit trail integrity

## Controls

### Key Management & Custody
- Never hardcode keys. Use environment variables or a secrets manager.
- Prefer keys with **trade-only** permissions (no withdrawal, no transfer).
- Key rotation policy (e.g., every 90 days or on suspicion).
- For higher-security research: patterns inspired by Trusted Execution Environments (Intel TDX / AMD SEV-SNP) where signing material never leaves an enclave. Remote attestation for trade authorization.
- Hardware security modules (HSM) or cloud KMS for production-grade deployments.

### Network & Transport
- TLS 1.3 only for all external connections.
- Certificate pinning where feasible.
- IP allowlisting on exchange API keys.
- Outbound firewall rules restricting destinations to known exchange endpoints and monitoring services.

### Access Control & Least Privilege
- Principle of least privilege for all agents and services.
- Internal service-to-service authentication (mTLS or short-lived tokens).
- No agent receives raw API keys in context.

### Data Protection
- Encryption at rest for sensitive state (AES-256-GCM recommended).
- Encryption in transit (TLS).
- Minimize retention of personally identifiable or sensitive trading data.
- Immutable audit logs (append-only, optionally HMAC-chained or signed).

### Runtime Protections
- Circuit breakers on external API calls.
- Rate-limit awareness and backoff.
- Kill switches at multiple levels (strategy, account, platform).
- Anomaly detection on order flow and API usage.

### Development & Supply Chain
- Dependency pinning and regular vulnerability scanning (e.g., Dependabot, pip-audit).
- Signed commits and protected branches recommended.
- Secret scanning in CI.
- No secrets in logs or exception traces.

### Operational Security
- Regular security audits and penetration testing for any live research environment.
- Incident response plan including key revocation and position flattening procedures.
- Monitoring and alerting on authentication failures, unusual volume, and error rates.

## Audit Logging Requirements

Every decision, risk-gate result, order attempt, and fill should be logged with:
- Timestamp (UTC)
- Correlation / request ID
- Inputs (redacted where necessary)
- Decision and rationale
- Outcome

Logs should support forensic reconstruction of any trading session.
