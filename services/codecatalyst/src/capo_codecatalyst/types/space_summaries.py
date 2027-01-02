"""Generated from Smithy shape ``com.amazonaws.codecatalyst#SpaceSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecatalyst.types.space_summary

SpaceSummaries: TypeAlias = list["capo_codecatalyst.types.space_summary.SpaceSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SpaceSummaries:
    import capo_codecatalyst.types.space_summary

    out: SpaceSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codecatalyst.types.space_summary._deserialize_json(item))
    return out
