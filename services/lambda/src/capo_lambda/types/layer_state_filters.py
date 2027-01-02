"""Generated from Smithy shape ``com.amazonaws.lambda#LayerStateFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lambda.types.layer_state_filter

LayerStateFilters: TypeAlias = list[
    "capo_lambda.types.layer_state_filter.LayerStateFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: LayerStateFilters) -> list:
    import capo_lambda.types.layer_state_filter

    out: list = []
    for item in value:
        out.append(capo_lambda.types.layer_state_filter._serialize_json(item))
    return out
