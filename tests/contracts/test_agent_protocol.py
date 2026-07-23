from autoqa_agent_protocol.models import AgentState, AgentResponse, AgentStatus


def test_status_values() -> None:
    values = {s.value for s in AgentStatus}
    assert values == {
        "PENDING", "RUNNING", "WAITING_FOR_EVIDENCE", "WAITING_FOR_HUMAN",
        "SUCCEEDED", "FAILED", "REJECTED", "CANCELLED",
    }

def test_state_has_required_fields() -> None:
    state = AgentState(run_id="r1", workspace_id="ws1", current_phase="INGEST")
    assert state.run_id and state.workspace_id and state.current_phase
    assert state.attempt >= 0

def test_response_structure() -> None:
    resp = AgentResponse(summary="s", structured_result={}, evidence=[], confidence=0.9)
    assert 0.0 <= resp.confidence <= 1.0
