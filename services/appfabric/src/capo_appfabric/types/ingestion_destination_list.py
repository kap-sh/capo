"""Generated from Smithy shape ``com.amazonaws.appfabric#IngestionDestinationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appfabric.types.ingestion_destination_summary

IngestionDestinationList: TypeAlias = list[
    "capo_appfabric.types.ingestion_destination_summary.IngestionDestinationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IngestionDestinationList:
    import capo_appfabric.types.ingestion_destination_summary

    out: IngestionDestinationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appfabric.types.ingestion_destination_summary._deserialize_json(item)
        )
    return out
