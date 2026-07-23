from __future__ import annotations

from autoqa_agent_protocol.state_machine import OrchestratorPhase, TransitionTable


class Orchestrator:
    def __init__(self, phase: OrchestratorPhase = OrchestratorPhase.INGEST) -> None:
        self.phase = phase
        self.transition_table = TransitionTable()

    def advance(self, target: OrchestratorPhase) -> bool:
        if self.transition_table.is_valid_transition(self.phase, target):
            self.phase = target
            return True
        return False

    def current(self) -> OrchestratorPhase:
        return self.phase
