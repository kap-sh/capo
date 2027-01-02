"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#UserTurnInputSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_lex_models_v2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_lex_models_v2.types.input_session_state_specification
    import capo_lex_models_v2.types.string_map
    import capo_lex_models_v2.types.utterance_input_specification


class UserTurnInputSpecification(TypedDict, closed=True):
    utterance_input: "capo_lex_models_v2.types.utterance_input_specification.UtteranceInputSpecification"
    """<p>The utterance input in the user turn.</p>"""
    request_attributes: NotRequired["capo_lex_models_v2.types.string_map.StringMap"]
    """<p>Request attributes of the user turn.</p>"""
    session_state: NotRequired[
        "capo_lex_models_v2.types.input_session_state_specification.InputSessionStateSpecification"
    ]
    """<p>Contains information about the session state in the input.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UserTurnInputSpecification:
    out: UserTurnInputSpecification = {}  # type: ignore[typeddict-item]
    if data.get("utteranceInput") is not None:
        import capo_lex_models_v2.types.utterance_input_specification

        out["utterance_input"] = (
            capo_lex_models_v2.types.utterance_input_specification._deserialize_json(
                data["utteranceInput"]
            )
        )
    else:
        raise DeserializationError(
            "UserTurnInputSpecification.utterance_input required"
        )
    if data.get("requestAttributes") is not None:
        import capo_lex_models_v2.types.string_map

        out["request_attributes"] = (
            capo_lex_models_v2.types.string_map._deserialize_json(
                data["requestAttributes"]
            )
        )
    if data.get("sessionState") is not None:
        import capo_lex_models_v2.types.input_session_state_specification

        out["session_state"] = (
            capo_lex_models_v2.types.input_session_state_specification._deserialize_json(
                data["sessionState"]
            )
        )
    return out
