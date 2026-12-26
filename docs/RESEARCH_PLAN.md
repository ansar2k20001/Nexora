# NEXORA OS — Initial Research Plan

## Working title

**An Explainable Hybrid Compute Routing Layer for an AI-Native, Quantum-Aware Universal Computing Environment**

## Abstract

This project investigates an orchestration layer for a future computing environment that can coordinate classical processors, AI accelerators, quantum simulators and remote quantum processing units. Current quantum software stacks provide tools for circuit construction, compilation and hardware access, while general-purpose operating systems primarily manage classical processes and devices. The project will prototype an explainable workload-routing policy that considers workload type, quantum suitability, hardware availability and execution constraints before recommending an execution path. A reproducible Bell-state experiment will establish the initial simulator and hardware workflow. Subsequent experiments will measure circuit characteristics, execution overhead, output distributions and resource use, while distinguishing simulator results from real-QPU results. The initial deliverable is a user-space prototype and experimental evaluation, not a complete operating system or a claim of quantum advantage.

## Research question

How can an explainable orchestration layer select between classical and quantum execution paths while accounting for workload suitability, hardware availability, execution overhead and result reliability?

## Initial hypotheses

- H1: A policy that checks quantum-workload suitability and QPU availability will avoid inappropriate QPU submissions compared with a naive policy that sends all workloads to a QPU.
- H2: For small demonstration circuits, end-to-end QPU execution time may be dominated by queueing and service overhead rather than circuit execution.
- H3: Recording backend and circuit metadata makes hardware-versus-simulator comparisons more reproducible.

These are hypotheses to test, not established findings.

## Experimental stages

### Stage 1 — Local baseline
- Run a Bell-state circuit using Qiskit Aer.
- Save counts, package versions, shots and circuit metadata.
- Verify expected correlated outcomes, allowing for finite-shot variation.

### Stage 2 — Real hardware workflow
- If the account and backend permit, transpile the circuit for a named IBM backend.
- Submit a low-shot job only after checking current account resource usage.
- Record backend, job ID, timestamp, shots, counts and transpiled circuit properties.
- Do not assume account credits correspond to a fixed number of QPU minutes.

### Stage 3 — Scheduler baseline
Compare:
1. Classical-only policy.
2. Naive QPU policy.
3. NEXORA rule-based policy.

Evaluate routing appropriateness, submission count, end-to-end latency, resource use and result quality. Do not claim speedup unless measurements support it.

### Stage 4 — Expanded workloads
After the basic pipeline works, select workloads with a defensible quantum formulation. Possible candidates include small optimisation instances or sampling tasks. Compare against strong classical baselines and report problem size and limitations.

## Metrics

- Queue time, where exposed by the service.
- End-to-end wall-clock time.
- Circuit depth and two-qubit gate count.
- Shots and measurement counts.
- Backend calibration/fidelity metadata when available.
- Output quality against an analytically known or classical reference.
- Estimated resource consumption and routing reason.

## Limitations

A Bell-state experiment validates a toolchain and measurement workflow; it does not demonstrate quantum advantage. Small circuits are not representative of useful industrial workloads. Simulator performance is not a proxy for QPU performance. Hardware access depends on IBM account entitlements, backend availability and usage limits.

## Expected outputs

1. Reproducible code and instructions.
2. A workload-routing prototype.
3. Simulator and, if access permits, hardware experiment records.
4. A comparative evaluation with limitations.
5. A roadmap for deeper OS and runtime integration.

## Reproducibility and security

Use synthetic or public non-sensitive data. Do not upload confidential datasets to remote services. Never commit API tokens. Report failed, cancelled and incomplete experiments where relevant. Record exact software versions and execution conditions.
