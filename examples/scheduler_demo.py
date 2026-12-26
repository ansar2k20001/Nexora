from nexora.scheduler import Workload, route_workload

examples = [
    Workload(name="sales_report", workload_type="classical"),
    Workload(name="image_classifier", workload_type="ai"),
    Workload(
        name="bell_state_experiment",
        workload_type="quantum_circuit",
        requires_quantum_circuit=True,
        qpu_available=True,
        allow_remote_qpu=False,
    ),
    Workload(
        name="approved_qpu_experiment",
        workload_type="quantum_circuit",
        requires_quantum_circuit=True,
        qpu_available=True,
        allow_remote_qpu=True,
    ),
]

for workload in examples:
    decision = route_workload(workload)
    print(f"{workload.name}: {decision.device.value}")
    print(f"  Reason: {decision.reason}")
