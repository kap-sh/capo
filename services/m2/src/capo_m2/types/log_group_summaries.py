"""Generated from Smithy shape ``com.amazonaws.m2#LogGroupSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_m2.types.log_group_summary

LogGroupSummaries: TypeAlias = list["capo_m2.types.log_group_summary.LogGroupSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LogGroupSummaries:
    import capo_m2.types.log_group_summary

    out: LogGroupSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_m2.types.log_group_summary._deserialize_json(item))
    return out
