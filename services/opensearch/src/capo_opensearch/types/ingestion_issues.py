"""Generated from Smithy shape ``com.amazonaws.opensearch#IngestionIssues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.ingestion_issue

IngestionIssues: TypeAlias = list[
    "capo_opensearch.types.ingestion_issue.IngestionIssue"
]


# --- restJson1 ser/de ---
def serialize_json(value: IngestionIssues) -> list:
    import capo_opensearch.types.ingestion_issue

    out: list = []
    for item in value:
        out.append(capo_opensearch.types.ingestion_issue.serialize_json(item))
    return out


def deserialize_json(data: list) -> IngestionIssues:
    import capo_opensearch.types.ingestion_issue

    out: IngestionIssues = []
    for item in data:
        if item is None:
            continue
        out.append(capo_opensearch.types.ingestion_issue.deserialize_json(item))
    return out
