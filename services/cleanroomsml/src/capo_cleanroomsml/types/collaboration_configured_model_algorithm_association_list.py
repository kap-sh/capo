"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#CollaborationConfiguredModelAlgorithmAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanroomsml.types.collaboration_configured_model_algorithm_association_summary

CollaborationConfiguredModelAlgorithmAssociationList: TypeAlias = list[
    "capo_cleanroomsml.types.collaboration_configured_model_algorithm_association_summary.CollaborationConfiguredModelAlgorithmAssociationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(
    data: list,
) -> CollaborationConfiguredModelAlgorithmAssociationList:
    import capo_cleanroomsml.types.collaboration_configured_model_algorithm_association_summary

    out: CollaborationConfiguredModelAlgorithmAssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanroomsml.types.collaboration_configured_model_algorithm_association_summary._deserialize_json(
                item
            )
        )
    return out
