"""Generated from Smithy shape ``com.amazonaws.opensearch#NaturalLanguageQueryGenerationOptionsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.natural_language_query_generation_desired_state


class NaturalLanguageQueryGenerationOptionsInput(TypedDict, closed=True):
    desired_state: NotRequired[
        "capo_opensearch.types.natural_language_query_generation_desired_state.NaturalLanguageQueryGenerationDesiredState"
    ]
    """<p>The desired state of the natural language query generation feature. Valid values are ENABLED and DISABLED.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: NaturalLanguageQueryGenerationOptionsInput) -> dict:
    out: dict = {}
    if "desired_state" in value:
        import capo_opensearch.types.natural_language_query_generation_desired_state

        out["DesiredState"] = (
            capo_opensearch.types.natural_language_query_generation_desired_state._serialize_json(
                value["desired_state"]
            )
        )
    return out
