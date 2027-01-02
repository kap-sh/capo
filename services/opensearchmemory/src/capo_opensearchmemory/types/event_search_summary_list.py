"""Generated from Smithy shape ``com.amazonaws.opensearchmemory#EventSearchSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_opensearchmemory.types.event_search_summary

EventSearchSummaryList: TypeAlias = list[
    "capo_opensearchmemory.types.event_search_summary.EventSearchSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> EventSearchSummaryList:
    import capo_opensearchmemory.types.event_search_summary

    out: EventSearchSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_opensearchmemory.types.event_search_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out


def _redact_sensitive(value: EventSearchSummaryList) -> list[Any]:
    import capo_opensearchmemory.types.event_search_summary

    return [
        capo_opensearchmemory.types.event_search_summary._redact_sensitive(item)
        for item in value
    ]
