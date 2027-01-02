"""Generated from Smithy shape ``com.amazonaws.opensearchmemory#MemorySearchSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_opensearchmemory.types.memory_search_summary

MemorySearchSummaryList: TypeAlias = list[
    "capo_opensearchmemory.types.memory_search_summary.MemorySearchSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> MemorySearchSummaryList:
    import capo_opensearchmemory.types.memory_search_summary

    out: MemorySearchSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_opensearchmemory.types.memory_search_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out


def _redact_sensitive(value: MemorySearchSummaryList) -> list[Any]:
    import capo_opensearchmemory.types.memory_search_summary

    return [
        capo_opensearchmemory.types.memory_search_summary._redact_sensitive(item)
        for item in value
    ]
