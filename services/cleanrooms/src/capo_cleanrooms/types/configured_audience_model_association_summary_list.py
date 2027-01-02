"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ConfiguredAudienceModelAssociationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.configured_audience_model_association_summary

ConfiguredAudienceModelAssociationSummaryList: TypeAlias = list[
    "capo_cleanrooms.types.configured_audience_model_association_summary.ConfiguredAudienceModelAssociationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConfiguredAudienceModelAssociationSummaryList:
    import capo_cleanrooms.types.configured_audience_model_association_summary

    out: ConfiguredAudienceModelAssociationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanrooms.types.configured_audience_model_association_summary._deserialize_json(
                item
            )
        )
    return out
