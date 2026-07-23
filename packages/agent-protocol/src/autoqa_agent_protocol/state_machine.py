from __future__ import annotations

from enum import Enum


class OrchestratorPhase(str, Enum):
    INGEST = "INGEST"
    ANALYZE_REPOSITORY = "ANALYZE_REPOSITORY"
    MODEL_PRODUCT = "MODEL_PRODUCT"
    PLAN_JOURNEY = "PLAN_JOURNEY"
    EXECUTE_BROWSER = "EXECUTE_BROWSER"
    COLLECT_EVIDENCE = "COLLECT_EVIDENCE"
    JUDGE_RESULT = "JUDGE_RESULT"
    REPRODUCE_BUG = "REPRODUCE_BUG"
    LOCALIZE_SOURCE = "LOCALIZE_SOURCE"
    PROPOSE_PATCH = "PROPOSE_PATCH"
    HUMAN_PATCH_APPROVAL = "HUMAN_PATCH_APPROVAL"
    APPLY_PATCH = "APPLY_PATCH"
    BUILD = "BUILD"
    VERIFY = "VERIFY"
    REGRESSION = "REGRESSION"
    HUMAN_MERGE_APPROVAL = "HUMAN_MERGE_APPROVAL"
    REMEMBER = "REMEMBER"
    COMPLETE = "COMPLETE"


FAILURE_TRANSITIONS = {"RETRY", "ESCALATE_MODEL", "REPLAN", "REQUEST_HUMAN", "REJECT_PATCH", "ROLLBACK", "STOP"}


_LINEAR = [
    OrchestratorPhase.INGEST,
    OrchestratorPhase.ANALYZE_REPOSITORY,
    OrchestratorPhase.MODEL_PRODUCT,
    OrchestratorPhase.PLAN_JOURNEY,
    OrchestratorPhase.EXECUTE_BROWSER,
    OrchestratorPhase.COLLECT_EVIDENCE,
    OrchestratorPhase.JUDGE_RESULT,
    OrchestratorPhase.REPRODUCE_BUG,
    OrchestratorPhase.LOCALIZE_SOURCE,
    OrchestratorPhase.PROPOSE_PATCH,
    OrchestratorPhase.HUMAN_PATCH_APPROVAL,
    OrchestratorPhase.APPLY_PATCH,
    OrchestratorPhase.BUILD,
    OrchestratorPhase.VERIFY,
    OrchestratorPhase.REGRESSION,
    OrchestratorPhase.HUMAN_MERGE_APPROVAL,
    OrchestratorPhase.REMEMBER,
    OrchestratorPhase.COMPLETE,
]


class TransitionTable:
    def __init__(self) -> None:
        self._forward = {}
        for i in range(len(_LINEAR) - 1):
            self._forward[_LINEAR[i]] = _LINEAR[i + 1]
        for phase in OrchestratorPhase:
            if phase not in self._forward:
                self._forward[phase] = None

    def next_phase(self, phase: OrchestratorPhase) -> OrchestratorPhase | None:
        return self._forward.get(phase)

    def is_valid_transition(self, current: OrchestratorPhase, target: OrchestratorPhase) -> bool:
        if self.next_phase(current) == target:
            return True
        if target.name in FAILURE_TRANSITIONS:
            return True
        return False

    def valid_failure_actions(self) -> set[str]:
        return set(FAILURE_TRANSITIONS)
