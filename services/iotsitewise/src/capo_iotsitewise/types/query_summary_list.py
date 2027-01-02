"""Generated from Smithy shape ``com.amazonaws.iotsitewise#QuerySummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.query_summary

QuerySummaryList: TypeAlias = list["capo_iotsitewise.types.query_summary.QuerySummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QuerySummaryList:
    import capo_iotsitewise.types.query_summary

    out: QuerySummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.query_summary._deserialize_json(item))
    return out
