"""Generated from Smithy shape ``com.amazonaws.datazone#LineageEventSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.lineage_event_summary

LineageEventSummaries: TypeAlias = list[
    "capo_datazone.types.lineage_event_summary.LineageEventSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LineageEventSummaries:
    import capo_datazone.types.lineage_event_summary

    out: LineageEventSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.lineage_event_summary._deserialize_json(item))
    return out
