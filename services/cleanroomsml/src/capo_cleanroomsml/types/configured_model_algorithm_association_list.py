"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#ConfiguredModelAlgorithmAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanroomsml.types.configured_model_algorithm_association_summary

ConfiguredModelAlgorithmAssociationList: TypeAlias = list[
    "capo_cleanroomsml.types.configured_model_algorithm_association_summary.ConfiguredModelAlgorithmAssociationSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ConfiguredModelAlgorithmAssociationList:
    import capo_cleanroomsml.types.configured_model_algorithm_association_summary

    out: ConfiguredModelAlgorithmAssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanroomsml.types.configured_model_algorithm_association_summary.deserialize_json(
                item
            )
        )
    return out
