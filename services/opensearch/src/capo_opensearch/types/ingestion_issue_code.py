"""Generated from Smithy shape ``com.amazonaws.opensearch#IngestionIssueCode``."""

from typing import Literal, TypeAlias, cast

"""<p>The code that identifies an ingestion issue.</p>"""
IngestionIssueCode: TypeAlias = Literal[
    "SOURCE_ACCESS_DENIED",
    "SOURCE_RESOURCE_NOT_FOUND",
    "DESTINATION_ACCESS_DENIED",
    "DESTINATION_RESOURCE_NOT_FOUND",
    "INTERNAL_SERVER_ERROR",
]


# --- restJson1 ser/de ---
def serialize_json(value: IngestionIssueCode) -> str:
    return value


def deserialize_json(data: str) -> IngestionIssueCode:
    return cast(IngestionIssueCode, data)
