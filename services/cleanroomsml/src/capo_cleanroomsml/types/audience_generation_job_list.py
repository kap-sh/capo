"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#AudienceGenerationJobList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanroomsml.types.audience_generation_job_summary

AudienceGenerationJobList: TypeAlias = list[
    "capo_cleanroomsml.types.audience_generation_job_summary.AudienceGenerationJobSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AudienceGenerationJobList:
    import capo_cleanroomsml.types.audience_generation_job_summary

    out: AudienceGenerationJobList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanroomsml.types.audience_generation_job_summary._deserialize_json(
                item
            )
        )
    return out
