"""Generated from Smithy shape ``com.amazonaws.s3vectors#ListIndexesOutputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_s3vectors.types.index_summary

ListIndexesOutputList: TypeAlias = list[
    "capo_s3vectors.types.index_summary.IndexSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListIndexesOutputList:
    import capo_s3vectors.types.index_summary

    out: ListIndexesOutputList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_s3vectors.types.index_summary._deserialize_json(item))
    return out
