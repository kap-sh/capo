"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#UserTurnSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_lex_models_v2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_lex_models_v2.types.user_turn_input_specification
    import capo_lex_models_v2.types.user_turn_output_specification


class UserTurnSpecification(TypedDict, closed=True):
    input: "capo_lex_models_v2.types.user_turn_input_specification.UserTurnInputSpecification"
    """<p>Contains information about the user messages in the turn in the input.</p>"""
    expected: "capo_lex_models_v2.types.user_turn_output_specification.UserTurnOutputSpecification"
    """<p>Contains results about the expected output for the user turn.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UserTurnSpecification:
    out: UserTurnSpecification = {}  # type: ignore[typeddict-item]
    if data.get("input") is not None:
        import capo_lex_models_v2.types.user_turn_input_specification

        out["input"] = (
            capo_lex_models_v2.types.user_turn_input_specification._deserialize_json(
                data["input"]
            )
        )
    else:
        raise DeserializationError("UserTurnSpecification.input required")
    if data.get("expected") is not None:
        import capo_lex_models_v2.types.user_turn_output_specification

        out["expected"] = (
            capo_lex_models_v2.types.user_turn_output_specification._deserialize_json(
                data["expected"]
            )
        )
    else:
        raise DeserializationError("UserTurnSpecification.expected required")
    return out
