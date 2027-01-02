"""Generated from Smithy shape ``com.amazonaws.cleanrooms#CollaborationConfiguredAudienceModelAssociationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.collaboration_configured_audience_model_association_summary

CollaborationConfiguredAudienceModelAssociationSummaryList: TypeAlias = list[
    "capo_cleanrooms.types.collaboration_configured_audience_model_association_summary.CollaborationConfiguredAudienceModelAssociationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(
    data: list,
) -> CollaborationConfiguredAudienceModelAssociationSummaryList:
    import capo_cleanrooms.types.collaboration_configured_audience_model_association_summary

    out: CollaborationConfiguredAudienceModelAssociationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanrooms.types.collaboration_configured_audience_model_association_summary._deserialize_json(
                item
            )
        )
    return out
