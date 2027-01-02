"""Generated from Smithy shape ``com.amazonaws.ssmincidents#EventSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_incidents.types.event_summary

EventSummaryList: TypeAlias = list[
    "capo_ssm_incidents.types.event_summary.EventSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EventSummaryList:
    import capo_ssm_incidents.types.event_summary

    out: EventSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm_incidents.types.event_summary._deserialize_json(item))
    return out
