# RetryBudgetLab — measured local run

Bounded retry/backoff state-machine simulation with fixed half-second attempts. No actual HTTP transport, jitter experiment or external side effects.

## Results

```json
{
  "cases": [
    {
      "name": "transient",
      "result": {
        "attempts": [
          "transient",
          "transient",
          "success"
        ],
        "elapsed_simulated": 2.1,
        "success": true
      }
    },
    {
      "name": "tight_deadline",
      "result": {
        "attempts": [
          "transient"
        ],
        "elapsed_simulated": 0.5,
        "success": false
      }
    },
    {
      "name": "permanent",
      "result": {
        "attempts": [
          "permanent"
        ],
        "elapsed_simulated": 0.5,
        "success": false
      }
    },
    {
      "name": "no_budget",
      "result": {
        "attempts": [],
        "elapsed_simulated": 0.0,
        "success": false
      }
    }
  ],
  "checks": [
    "Permanent failure never retried",
    "Insufficient deadline prevents attempt",
    "Transient sequence recovers within budget"
  ],
  "scope": "Bounded retry/backoff state-machine simulation with fixed half-second attempts. No actual HTTP transport, jitter experiment or external side effects."
}
```

Local experiment assertions passed. This does not establish production readiness or performance on real customer data. Source fingerprints and dependency versions are in results.json.
