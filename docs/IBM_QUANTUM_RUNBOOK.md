# IBM Quantum Runbook

This is an optional hardware experiment. Run locally on Aer first.

## Before submitting

1. Sign in to the official IBM Quantum platform.
2. Check the current plan, resource units/credits, expiry, backend access and usage policy.
3. Confirm the backend is available and appropriate for a small test.
4. Keep the token in an environment variable; never paste it into source code, a notebook committed to Git, an issue or a screenshot.
5. Start with a small shot count, such as 128 or 256.

Do not assume a displayed credit balance converts directly into QPU minutes or a fixed number of jobs. Check current IBM documentation and your dashboard.

## Install

```bash
pip install -r requirements.txt
pip install -r requirements-ibm.txt
```

## Set token

PowerShell:

```powershell
$env:IBM_QUANTUM_TOKEN="YOUR_TOKEN"
```

Linux/macOS:

```bash
export IBM_QUANTUM_TOKEN="YOUR_TOKEN"
```

## Run

```bash
python experiments/ibm_bell_state.py --backend YOUR_BACKEND_NAME --shots 256
```

The backend name must be available to your account. The script requires it explicitly; it does not silently choose a backend or submit jobs during installation.

## Record results

Keep date/time, backend name, job ID, shots, counts, transpiled circuit depth and operation counts, plus errors and caveats.

Never publish your API token or private account information.

## Troubleshooting

- Authentication error: verify token and current IBM platform channel/account setup.
- Backend not found: check backend name and account access.
- Queue delay: do not repeatedly resubmit; check job status.
- API changes: consult current Qiskit IBM Runtime documentation and update dependencies only after testing.
