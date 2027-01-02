"""Generated from Smithy shape ``com.amazonaws.deadline#VolumeSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.volume_summary

VolumeSummaries: TypeAlias = list["capo_deadline.types.volume_summary.VolumeSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> VolumeSummaries:
    import capo_deadline.types.volume_summary

    out: VolumeSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.volume_summary._deserialize_json(item))
    return out
