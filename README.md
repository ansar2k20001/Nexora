# NEXORA OS
### Research prototype for an AI-native, quantum-aware universal computing environment

**Status:** Early research prototype — not a complete operating system.

NEXORA OS explores how a unified computing environment could coordinate classical processors, AI accelerators, quantum simulators and remote quantum processing units (QPUs). The initial research contribution is an explainable hybrid-compute routing prototype and a reproducible quantum experiment workflow.

## Research question

Can an orchestration layer make defensible CPU/GPU/QPU execution decisions by considering workload suitability, execution overhead, hardware availability, circuit characteristics and result quality?

## Included

- Explainable workload router (`nexora/scheduler.py`).
- Bell-state experiment using local Qiskit Aer simulation.
- Optional IBM Quantum hardware experiment.
- Initial architecture, research plan and benchmark template.
- Automated scheduler tests.

## Honest scope

This repository is **not** a new kernel or a finished operating system. The scheduler is a research baseline, not a production scheduler. No quantum advantage or speedup is claimed. The IBM hardware script has not been run merely by publishing this repository. Record hardware results only after actually running an experiment.

Universal Windows, macOS, Linux, Android and iOS application compatibility is a long-term research goal, not a current feature.

## Quick start

Python 3.10+ recommended.

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# Linux/macOS:
source .venv/bin/activate

python -m pip install --upgrade pip
pip install -r requirements.txt
python experiments/bell_state_simulator.py
python examples/scheduler_demo.py
python -m pytest
```

## Optional IBM Quantum hardware run

Install the IBM Runtime dependency:

```bash
pip install -r requirements-ibm.txt
```

Set your token as an environment variable. Never commit it.

```powershell
# Windows PowerShell
$env:IBM_QUANTUM_TOKEN="YOUR_TOKEN"
```

```bash
# Linux/macOS
export IBM_QUANTUM_TOKEN="YOUR_TOKEN"
```

Then use an exact backend name available to your account:

```bash
python experiments/ibm_bell_state.py --backend YOUR_BACKEND_NAME --shots 256
```

Check your IBM dashboard for current plan, access, resource units/credits, expiry and usage rules before submitting. Do not assume credits convert directly into QPU minutes.

## Repository structure

```text
nexora-os/
├── docs/
│   ├── ARCHITECTURE.md
│   ├── RESEARCH_PLAN.md
│   └── IBM_QUANTUM_RUNBOOK.md
├── experiments/
│   ├── bell_state_simulator.py
│   └── ibm_bell_state.py
├── examples/
│   └── scheduler_demo.py
├── nexora/
│   ├── __init__.py
│   └── scheduler.py
├── results/
│   └── benchmark_template.csv
├── tests/
│   └── test_scheduler.py
├── requirements.txt
├── requirements-ibm.txt
├── .env.example
├── .gitignore
└── LICENSE
```

## Research integrity

Keep simulator and hardware results separate. Record date, backend, shots, circuit depth, transpilation settings, job ID, counts and measurement statistics. Do not describe a simulator result as a real-QPU result.

## Next milestones

1. Reproduce the local Bell-state simulator experiment.
2. Validate the IBM Runtime workflow with a small hardware job, if eligible.
3. Add a benchmark harness and collect repeated measurements.
4. Compare routing decisions against fixed-policy baselines.
5. Expand to carefully selected hybrid workloads.
6. Investigate OS-level integration and application compatibility.

MIT licensed. See `LICENSE`.
