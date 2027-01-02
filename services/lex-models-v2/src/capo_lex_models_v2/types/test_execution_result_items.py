"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#TestExecutionResultItems``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.conversation_level_test_results
    import capo_lex_models_v2.types.intent_classification_test_results
    import capo_lex_models_v2.types.intent_level_slot_resolution_test_results
    import capo_lex_models_v2.types.overall_test_results
    import capo_lex_models_v2.types.utterance_level_test_results


class TestExecutionResultItems(TypedDict, closed=True):
    overall_test_results: NotRequired[
        "capo_lex_models_v2.types.overall_test_results.OverallTestResults"
    ]
    """<p>Overall results for the test execution, including the breakdown of conversations and single-input utterances.</p>"""
    conversation_level_test_results: NotRequired[
        "capo_lex_models_v2.types.conversation_level_test_results.ConversationLevelTestResults"
    ]
    """<p>Results related to conversations in the test set, including metrics about success and failure of conversations and intent and slot failures.</p>"""
    intent_classification_test_results: NotRequired[
        "capo_lex_models_v2.types.intent_classification_test_results.IntentClassificationTestResults"
    ]
    """<p>Intent recognition results aggregated by intent name. The aggregated results contain success and failure rates of intent recognition, speech transcriptions, and end-to-end conversations.</p>"""
    intent_level_slot_resolution_test_results: NotRequired[
        "capo_lex_models_v2.types.intent_level_slot_resolution_test_results.IntentLevelSlotResolutionTestResults"
    ]
    """<p>Slot resolution results aggregated by intent and slot name. The aggregated results contain success and failure rates of slot resolution, speech transcriptions, and end-to-end conversations</p>"""
    utterance_level_test_results: NotRequired[
        "capo_lex_models_v2.types.utterance_level_test_results.UtteranceLevelTestResults"
    ]
    """<p>Results related to utterances in the test set.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TestExecutionResultItems:
    out: TestExecutionResultItems = {}  # type: ignore[typeddict-item]
    if data.get("overallTestResults") is not None:
        import capo_lex_models_v2.types.overall_test_results

        out["overall_test_results"] = (
            capo_lex_models_v2.types.overall_test_results._deserialize_json(
                data["overallTestResults"]
            )
        )
    if data.get("conversationLevelTestResults") is not None:
        import capo_lex_models_v2.types.conversation_level_test_results

        out["conversation_level_test_results"] = (
            capo_lex_models_v2.types.conversation_level_test_results._deserialize_json(
                data["conversationLevelTestResults"]
            )
        )
    if data.get("intentClassificationTestResults") is not None:
        import capo_lex_models_v2.types.intent_classification_test_results

        out["intent_classification_test_results"] = (
            capo_lex_models_v2.types.intent_classification_test_results._deserialize_json(
                data["intentClassificationTestResults"]
            )
        )
    if data.get("intentLevelSlotResolutionTestResults") is not None:
        import capo_lex_models_v2.types.intent_level_slot_resolution_test_results

        out["intent_level_slot_resolution_test_results"] = (
            capo_lex_models_v2.types.intent_level_slot_resolution_test_results._deserialize_json(
                data["intentLevelSlotResolutionTestResults"]
            )
        )
    if data.get("utteranceLevelTestResults") is not None:
        import capo_lex_models_v2.types.utterance_level_test_results

        out["utterance_level_test_results"] = (
            capo_lex_models_v2.types.utterance_level_test_results._deserialize_json(
                data["utteranceLevelTestResults"]
            )
        )
    return out
