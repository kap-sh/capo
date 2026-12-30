"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ProtectedQuerySummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.protected_query_summary

ProtectedQuerySummaryList: TypeAlias = list[
    "capo_cleanrooms.types.protected_query_summary.ProtectedQuerySummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ProtectedQuerySummaryList:
    import capo_cleanrooms.types.protected_query_summary

    out: ProtectedQuerySummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cleanrooms.types.protected_query_summary.deserialize_json(item))
    return out
