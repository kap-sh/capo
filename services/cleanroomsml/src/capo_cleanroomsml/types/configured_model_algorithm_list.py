"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#ConfiguredModelAlgorithmList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanroomsml.types.configured_model_algorithm_summary

ConfiguredModelAlgorithmList: TypeAlias = list[
    "capo_cleanroomsml.types.configured_model_algorithm_summary.ConfiguredModelAlgorithmSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConfiguredModelAlgorithmList:
    import capo_cleanroomsml.types.configured_model_algorithm_summary

    out: ConfiguredModelAlgorithmList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanroomsml.types.configured_model_algorithm_summary._deserialize_json(
                item
            )
        )
    return out
