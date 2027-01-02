"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#AudienceModelList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanroomsml.types.audience_model_summary

AudienceModelList: TypeAlias = list[
    "capo_cleanroomsml.types.audience_model_summary.AudienceModelSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AudienceModelList:
    import capo_cleanroomsml.types.audience_model_summary

    out: AudienceModelList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanroomsml.types.audience_model_summary._deserialize_json(item)
        )
    return out
