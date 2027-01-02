"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#RuntimeSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.nlu_improvement_specification
    import capo_lex_models_v2.types.slot_resolution_improvement_specification


class RuntimeSettings(TypedDict, closed=True):
    slot_resolution_improvement: NotRequired[
        "capo_lex_models_v2.types.slot_resolution_improvement_specification.SlotResolutionImprovementSpecification"
    ]
    """<p>An object containing specifications for the assisted slot resolution feature.</p>"""
    nlu_improvement: NotRequired[
        "capo_lex_models_v2.types.nlu_improvement_specification.NluImprovementSpecification"
    ]
    """<p>An object containing specifications for the Assisted NLU feature within the bot's runtime settings. These settings determine how the bot processes and interprets user utterances during conversations.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RuntimeSettings) -> dict:
    out: dict = {}
    if "slot_resolution_improvement" in value:
        import capo_lex_models_v2.types.slot_resolution_improvement_specification

        out["slotResolutionImprovement"] = (
            capo_lex_models_v2.types.slot_resolution_improvement_specification._serialize_json(
                value["slot_resolution_improvement"]
            )
        )
    if "nlu_improvement" in value:
        import capo_lex_models_v2.types.nlu_improvement_specification

        out["nluImprovement"] = (
            capo_lex_models_v2.types.nlu_improvement_specification._serialize_json(
                value["nlu_improvement"]
            )
        )
    return out


def _deserialize_json(data: dict) -> RuntimeSettings:
    out: RuntimeSettings = {}  # type: ignore[typeddict-item]
    if data.get("slotResolutionImprovement") is not None:
        import capo_lex_models_v2.types.slot_resolution_improvement_specification

        out["slot_resolution_improvement"] = (
            capo_lex_models_v2.types.slot_resolution_improvement_specification._deserialize_json(
                data["slotResolutionImprovement"]
            )
        )
    if data.get("nluImprovement") is not None:
        import capo_lex_models_v2.types.nlu_improvement_specification

        out["nlu_improvement"] = (
            capo_lex_models_v2.types.nlu_improvement_specification._deserialize_json(
                data["nluImprovement"]
            )
        )
    return out
