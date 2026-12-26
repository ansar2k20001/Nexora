"""Run a Bell-state circuit on a local Qiskit Aer simulator."""
import json
from datetime import datetime, timezone

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator


def main(shots: int = 1024) -> None:
    if shots <= 0:
        raise ValueError("shots must be a positive integer")

    circuit = QuantumCircuit(2)
    circuit.h(0)
    circuit.cx(0, 1)
    circuit.measure_all()

    simulator = AerSimulator()
    result = simulator.run(circuit, shots=shots).result()
    counts = result.get_counts()

    record = {
        "experiment": "bell_state",
        "execution_type": "local_simulator",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "backend": "AerSimulator",
        "shots": shots,
        "counts": counts,
        "circuit_depth": circuit.depth(),
        "circuit_operations": dict(circuit.count_ops()),
        "note": "Simulator result; not a real-QPU measurement and not evidence of quantum advantage.",
    }
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
