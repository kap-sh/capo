"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#ConfiguredAudienceModelList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanroomsml.types.configured_audience_model_summary

ConfiguredAudienceModelList: TypeAlias = list[
    "capo_cleanroomsml.types.configured_audience_model_summary.ConfiguredAudienceModelSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConfiguredAudienceModelList:
    import capo_cleanroomsml.types.configured_audience_model_summary

    out: ConfiguredAudienceModelList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanroomsml.types.configured_audience_model_summary._deserialize_json(
                item
            )
        )
    return out
