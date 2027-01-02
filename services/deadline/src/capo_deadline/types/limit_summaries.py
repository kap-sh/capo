"""Generated from Smithy shape ``com.amazonaws.deadline#LimitSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.limit_summary

LimitSummaries: TypeAlias = list["capo_deadline.types.limit_summary.LimitSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LimitSummaries:
    import capo_deadline.types.limit_summary

    out: LimitSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.limit_summary._deserialize_json(item))
    return out
