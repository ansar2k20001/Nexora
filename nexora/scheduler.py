"""Small, explainable hybrid-compute routing baseline.

This is a research demonstration, not a production OS scheduler.
It does not estimate quantum speedup or submit jobs.
"""
from dataclasses import dataclass
from enum import Enum


class Device(str, Enum):
    CPU = "cpu"
    GPU = "gpu"
    NPU = "npu"
    QPU = "qpu"
    SIMULATOR = "quantum_simulator"


@dataclass(frozen=True)
class Workload:
    name: str
    workload_type: str  # "classical", "ai", or "quantum_circuit"
    requires_quantum_circuit: bool = False
    qpu_available: bool = False
    allow_remote_qpu: bool = False
    prefer_local_execution: bool = True


@dataclass(frozen=True)
class RoutingDecision:
    device: Device
    reason: str


def route_workload(workload: Workload) -> RoutingDecision:
    """Return a conservative, deterministic routing recommendation."""
    if workload.requires_quantum_circuit or workload.workload_type == "quantum_circuit":
        if workload.allow_remote_qpu and workload.qpu_available:
            return RoutingDecision(
                Device.QPU,
                "Quantum circuit requested; remote QPU is available and explicitly permitted.",
            )
        if workload.prefer_local_execution:
            return RoutingDecision(
                Device.SIMULATOR,
                "Quantum circuit requested; using a local simulator because remote QPU use is not permitted or available.",
            )
        return RoutingDecision(
            Device.CPU,
            "Quantum circuit requested, but no permitted QPU route is available; use a classical fallback or revise the workload.",
        )

    if workload.workload_type == "ai":
        return RoutingDecision(
            Device.GPU,
            "AI workload: GPU is the default recommendation when a supported GPU runtime is available.",
        )

    return RoutingDecision(
        Device.CPU,
        "General classical workload: CPU is the conservative default.",
    )
