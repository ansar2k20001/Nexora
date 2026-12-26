"""Optionally submit a small Bell-state circuit to an IBM Quantum backend.

Requires IBM_QUANTUM_TOKEN and explicit backend selection.
Check your account's current usage terms before running.
"""
import argparse
import json
import os
from datetime import datetime, timezone

from qiskit import QuantumCircuit, transpile
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--backend", required=True, help="Exact backend name available to your account")
    parser.add_argument("--shots", type=int, default=256)
    args = parser.parse_args()

    if args.shots < 1 or args.shots > 1024:
        raise SystemExit("For this initial experiment, choose between 1 and 1024 shots.")

    token = os.getenv("IBM_QUANTUM_TOKEN")
    if not token:
        raise SystemExit("Set IBM_QUANTUM_TOKEN in your environment; never hard-code your token.")

    service = QiskitRuntimeService(channel="ibm_quantum_platform", token=token)
    backend = service.backend(args.backend)

    circuit = QuantumCircuit(2)
    circuit.h(0)
    circuit.cx(0, 1)
    circuit.measure_all()

    isa_circuit = transpile(circuit, backend=backend, optimization_level=1)
    sampler = SamplerV2(mode=backend)
    job = sampler.run([isa_circuit], shots=args.shots)
    result = job.result()

    counts = result[0].data.meas.get_counts()
    record = {
        "experiment": "bell_state",
        "execution_type": "ibm_quantum_hardware",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "backend": args.backend,
        "job_id": job.job_id(),
        "shots": args.shots,
        "counts": counts,
        "transpiled_circuit_depth": isa_circuit.depth(),
        "transpiled_circuit_operations": dict(isa_circuit.count_ops()),
        "note": "Real hardware result. Interpret in light of backend noise, calibration and finite-shot statistics.",
    }
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
