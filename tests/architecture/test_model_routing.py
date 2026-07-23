from autoqa_cognitive_runtime.router import CognitiveRouter


def test_dom_extraction_is_deterministic() -> None:
    decision = CognitiveRouter().classify("dom_extraction")
    assert decision.selected_model.value == "deterministic"

def test_persona_drafting_is_fast() -> None:
    decision = CognitiveRouter().classify("persona_drafting")
    assert decision.selected_model.value == "fast"

def test_visual_ambiguity_is_multimodal() -> None:
    decision = CognitiveRouter().classify("visual_ambiguity")
    assert decision.selected_model.value == "multimodal"

def test_fault_localization_is_reasoning() -> None:
    decision = CognitiveRouter().classify("fault_localization")
    assert decision.selected_model.value == "reasoning"

def test_patch_creation_is_coding() -> None:
    decision = CognitiveRouter().classify("patch_creation")
    assert decision.selected_model.value == "coding"

def test_patch_verification_is_critic() -> None:
    decision = CognitiveRouter().classify("patch_verification")
    assert decision.selected_model.value == "critic"
