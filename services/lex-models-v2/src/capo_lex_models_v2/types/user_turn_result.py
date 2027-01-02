"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#UserTurnResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_lex_models_v2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_lex_models_v2.types.conversation_level_result_detail
    import capo_lex_models_v2.types.execution_error_details
    import capo_lex_models_v2.types.test_result_match_status
    import capo_lex_models_v2.types.user_turn_input_specification
    import capo_lex_models_v2.types.user_turn_output_specification


class UserTurnResult(TypedDict, closed=True):
    input: "capo_lex_models_v2.types.user_turn_input_specification.UserTurnInputSpecification"
    """<p>Contains information about the user messages in the turn in the input.</p>"""
    expected_output: "capo_lex_models_v2.types.user_turn_output_specification.UserTurnOutputSpecification"
    """<p>Contains information about the expected output for the user turn.</p>"""
    actual_output: NotRequired[
        "capo_lex_models_v2.types.user_turn_output_specification.UserTurnOutputSpecification"
    ]
    """<p>Contains information about the actual output for the user turn.</p>"""
    error_details: NotRequired[
        "capo_lex_models_v2.types.execution_error_details.ExecutionErrorDetails"
    ]
    end_to_end_result: NotRequired[
        "capo_lex_models_v2.types.test_result_match_status.TestResultMatchStatus"
    ]
    """<p>Specifies whether the expected and actual outputs match or not, or if there is an error in execution.</p>"""
    intent_match_result: NotRequired[
        "capo_lex_models_v2.types.test_result_match_status.TestResultMatchStatus"
    ]
    """<p>Specifies whether the expected and actual intents match or not.</p>"""
    slot_match_result: NotRequired[
        "capo_lex_models_v2.types.test_result_match_status.TestResultMatchStatus"
    ]
    """<p>Specifies whether the expected and actual slots match or not.</p>"""
    speech_transcription_result: NotRequired[
        "capo_lex_models_v2.types.test_result_match_status.TestResultMatchStatus"
    ]
    """<p>Specifies whether the expected and actual speech transcriptions match or not, or if there is an error in execution.</p>"""
    conversation_level_result: NotRequired[
        "capo_lex_models_v2.types.conversation_level_result_detail.ConversationLevelResultDetail"
    ]
    """<p>Contains information about the results related to the conversation associated with the user turn.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UserTurnResult:
    out: UserTurnResult = {}  # type: ignore[typeddict-item]
    if data.get("input") is not None:
        import capo_lex_models_v2.types.user_turn_input_specification

        out["input"] = (
            capo_lex_models_v2.types.user_turn_input_specification._deserialize_json(
                data["input"]
            )
        )
    else:
        raise DeserializationError("UserTurnResult.input required")
    if data.get("expectedOutput") is not None:
        import capo_lex_models_v2.types.user_turn_output_specification

        out["expected_output"] = (
            capo_lex_models_v2.types.user_turn_output_specification._deserialize_json(
                data["expectedOutput"]
            )
        )
    else:
        raise DeserializationError("UserTurnResult.expected_output required")
    if data.get("actualOutput") is not None:
        import capo_lex_models_v2.types.user_turn_output_specification

        out["actual_output"] = (
            capo_lex_models_v2.types.user_turn_output_specification._deserialize_json(
                data["actualOutput"]
            )
        )
    if data.get("errorDetails") is not None:
        import capo_lex_models_v2.types.execution_error_details

        out["error_details"] = (
            capo_lex_models_v2.types.execution_error_details._deserialize_json(
                data["errorDetails"]
            )
        )
    if data.get("endToEndResult") is not None:
        import capo_lex_models_v2.types.test_result_match_status

        out["end_to_end_result"] = (
            capo_lex_models_v2.types.test_result_match_status._deserialize_json(
                data["endToEndResult"]
            )
        )
    if data.get("intentMatchResult") is not None:
        import capo_lex_models_v2.types.test_result_match_status

        out["intent_match_result"] = (
            capo_lex_models_v2.types.test_result_match_status._deserialize_json(
                data["intentMatchResult"]
            )
        )
    if data.get("slotMatchResult") is not None:
        import capo_lex_models_v2.types.test_result_match_status

        out["slot_match_result"] = (
            capo_lex_models_v2.types.test_result_match_status._deserialize_json(
                data["slotMatchResult"]
            )
        )
    if data.get("speechTranscriptionResult") is not None:
        import capo_lex_models_v2.types.test_result_match_status

        out["speech_transcription_result"] = (
            capo_lex_models_v2.types.test_result_match_status._deserialize_json(
                data["speechTranscriptionResult"]
            )
        )
    if data.get("conversationLevelResult") is not None:
        import capo_lex_models_v2.types.conversation_level_result_detail

        out["conversation_level_result"] = (
            capo_lex_models_v2.types.conversation_level_result_detail._deserialize_json(
                data["conversationLevelResult"]
            )
        )
    return out
