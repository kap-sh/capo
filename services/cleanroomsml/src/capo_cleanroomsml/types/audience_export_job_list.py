"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#AudienceExportJobList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanroomsml.types.audience_export_job_summary

AudienceExportJobList: TypeAlias = list[
    "capo_cleanroomsml.types.audience_export_job_summary.AudienceExportJobSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AudienceExportJobList:
    import capo_cleanroomsml.types.audience_export_job_summary

    out: AudienceExportJobList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanroomsml.types.audience_export_job_summary._deserialize_json(item)
        )
    return out
