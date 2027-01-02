"""Generated from Smithy shape ``com.amazonaws.opensearch#IngestionInitialScan``."""

from typing import Literal, TypeAlias, cast

"""<p>Specifies whether an ingestion stream scans the objects that already exist in an Amazon S3 bucket before it begins processing Amazon S3 event notifications.</p>"""
IngestionInitialScan: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: IngestionInitialScan) -> str:
    return value


def _deserialize_json(data: str) -> IngestionInitialScan:
    return cast(IngestionInitialScan, data)
