from nexora.scheduler import Device, Workload, route_workload


def test_classical_workload_routes_to_cpu():
    decision = route_workload(Workload("report", "classical"))
    assert decision.device == Device.CPU


def test_ai_workload_routes_to_gpu():
    decision = route_workload(Workload("model", "ai"))
    assert decision.device == Device.GPU


def test_quantum_workload_defaults_to_simulator():
    decision = route_workload(
        Workload("circuit", "quantum_circuit", requires_quantum_circuit=True)
    )
    assert decision.device == Device.SIMULATOR


def test_qpu_requires_availability_and_explicit_permission():
    workload = Workload(
        "circuit",
        "quantum_circuit",
        requires_quantum_circuit=True,
        qpu_available=True,
        allow_remote_qpu=True,
    )
    assert route_workload(workload).device == Device.QPU


def test_unavailable_qpu_does_not_get_selected():
    workload = Workload(
        "circuit",
        "quantum_circuit",
        requires_quantum_circuit=True,
        qpu_available=False,
        allow_remote_qpu=True,
    )
    assert route_workload(workload).device == Device.SIMULATOR
