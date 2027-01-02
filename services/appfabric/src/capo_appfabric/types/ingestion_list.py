"""Generated from Smithy shape ``com.amazonaws.appfabric#IngestionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appfabric.types.ingestion_summary

IngestionList: TypeAlias = list[
    "capo_appfabric.types.ingestion_summary.IngestionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IngestionList:
    import capo_appfabric.types.ingestion_summary

    out: IngestionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appfabric.types.ingestion_summary._deserialize_json(item))
    return out
