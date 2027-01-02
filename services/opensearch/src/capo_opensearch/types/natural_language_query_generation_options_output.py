"""Generated from Smithy shape ``com.amazonaws.opensearch#NaturalLanguageQueryGenerationOptionsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.natural_language_query_generation_current_state
    import capo_opensearch.types.natural_language_query_generation_desired_state


class NaturalLanguageQueryGenerationOptionsOutput(TypedDict, closed=True):
    desired_state: NotRequired[
        "capo_opensearch.types.natural_language_query_generation_desired_state.NaturalLanguageQueryGenerationDesiredState"
    ]
    """<p>The desired state of the natural language query generation feature. Valid values are ENABLED and DISABLED.</p>"""
    current_state: NotRequired[
        "capo_opensearch.types.natural_language_query_generation_current_state.NaturalLanguageQueryGenerationCurrentState"
    ]
    """<p>The current state of the natural language query generation feature, indicating completion, in progress, or failure.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NaturalLanguageQueryGenerationOptionsOutput:
    out: NaturalLanguageQueryGenerationOptionsOutput = {}  # type: ignore[typeddict-item]
    if data.get("DesiredState") is not None:
        import capo_opensearch.types.natural_language_query_generation_desired_state

        out["desired_state"] = (
            capo_opensearch.types.natural_language_query_generation_desired_state._deserialize_json(
                data["DesiredState"]
            )
        )
    if data.get("CurrentState") is not None:
        import capo_opensearch.types.natural_language_query_generation_current_state

        out["current_state"] = (
            capo_opensearch.types.natural_language_query_generation_current_state._deserialize_json(
                data["CurrentState"]
            )
        )
    return out
