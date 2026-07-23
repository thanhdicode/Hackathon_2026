from autoqa_agent_protocol.state_machine import OrchestratorPhase, TransitionTable


def test_valid_linear_transition() -> None:
    table = TransitionTable()
    assert table.is_valid_transition(
        OrchestratorPhase.INGEST, OrchestratorPhase.ANALYZE_REPOSITORY
    )

def test_invalid_transition() -> None:
    table = TransitionTable()
    assert not table.is_valid_transition(
        OrchestratorPhase.INGEST, OrchestratorPhase.COMPLETE
    )

def test_failure_actions_available() -> None:
    table = TransitionTable()
    actions = table.valid_failure_actions()
    assert "RETRY" in actions
    assert "STOP" in actions
