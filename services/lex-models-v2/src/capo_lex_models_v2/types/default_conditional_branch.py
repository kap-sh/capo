"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#DefaultConditionalBranch``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.dialog_state
    import capo_lex_models_v2.types.response_specification


class DefaultConditionalBranch(TypedDict, closed=True):
    next_step: NotRequired["capo_lex_models_v2.types.dialog_state.DialogState"]
    """<p>The next step in the conversation.</p>"""
    response: NotRequired[
        "capo_lex_models_v2.types.response_specification.ResponseSpecification"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: DefaultConditionalBranch) -> dict:
    out: dict = {}
    if "next_step" in value:
        import capo_lex_models_v2.types.dialog_state

        out["nextStep"] = capo_lex_models_v2.types.dialog_state._serialize_json(
            value["next_step"]
        )
    if "response" in value:
        import capo_lex_models_v2.types.response_specification

        out["response"] = (
            capo_lex_models_v2.types.response_specification._serialize_json(
                value["response"]
            )
        )
    return out


def _deserialize_json(data: dict) -> DefaultConditionalBranch:
    out: DefaultConditionalBranch = {}  # type: ignore[typeddict-item]
    if data.get("nextStep") is not None:
        import capo_lex_models_v2.types.dialog_state

        out["next_step"] = capo_lex_models_v2.types.dialog_state._deserialize_json(
            data["nextStep"]
        )
    if data.get("response") is not None:
        import capo_lex_models_v2.types.response_specification

        out["response"] = (
            capo_lex_models_v2.types.response_specification._deserialize_json(
                data["response"]
            )
        )
    return out
