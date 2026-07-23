def test_all_service_packages_are_importable() -> None:
    from autoqa_control_plane import ports
    from autoqa_orchestrator import state_machine
    from autoqa_repository_analyzer import analyzer
    from autoqa_fault_localizer import fake_localizer
    from autoqa_verifier import verification_gate
    from autoqa_patch import fake_code_agent
    from autoqa_browser import ports as browser_ports
    assert ports
    assert state_machine
    assert analyzer
    assert fake_localizer
    assert verification_gate
    assert fake_code_agent
    assert browser_ports
