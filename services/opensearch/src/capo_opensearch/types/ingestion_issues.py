"""Generated from Smithy shape ``com.amazonaws.opensearch#IngestionIssues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.ingestion_issue

IngestionIssues: TypeAlias = list[
    "capo_opensearch.types.ingestion_issue.IngestionIssue"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IngestionIssues:
    import capo_opensearch.types.ingestion_issue

    out: IngestionIssues = []
    for item in data:
        if item is None:
            continue
        out.append(capo_opensearch.types.ingestion_issue._deserialize_json(item))
    return out
