"""Generated from Smithy shape ``com.amazonaws.opensearch#IngestionS3Statistics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.long


class IngestionS3Statistics(TypedDict, closed=True):
    objects_discovered: NotRequired["capo_opensearch.types.long.Long"]
    """<p>The number of Amazon S3 objects discovered for ingestion.</p>"""
    objects_ingested: NotRequired["capo_opensearch.types.long.Long"]
    """<p>The number of Amazon S3 objects successfully ingested.</p>"""
    objects_failed: NotRequired["capo_opensearch.types.long.Long"]
    """<p>The number of Amazon S3 objects that failed to be ingested.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: IngestionS3Statistics) -> dict:
    out: dict = {}
    if "objects_discovered" in value:
        out["ObjectsDiscovered"] = value["objects_discovered"]
    if "objects_ingested" in value:
        out["ObjectsIngested"] = value["objects_ingested"]
    if "objects_failed" in value:
        out["ObjectsFailed"] = value["objects_failed"]
    return out


def deserialize_json(data: dict) -> IngestionS3Statistics:
    out: IngestionS3Statistics = {}  # type: ignore[typeddict-item]
    if data.get("ObjectsDiscovered") is not None:
        out["objects_discovered"] = data["ObjectsDiscovered"]
    if data.get("ObjectsIngested") is not None:
        out["objects_ingested"] = data["ObjectsIngested"]
    if data.get("ObjectsFailed") is not None:
        out["objects_failed"] = data["ObjectsFailed"]
    return out
