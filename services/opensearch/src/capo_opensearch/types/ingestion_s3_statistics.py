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
def _deserialize_json(data: dict) -> IngestionS3Statistics:
    out: IngestionS3Statistics = {}  # type: ignore[typeddict-item]
    if data.get("ObjectsDiscovered") is not None:
        out["objects_discovered"] = data["ObjectsDiscovered"]
    if data.get("ObjectsIngested") is not None:
        out["objects_ingested"] = data["ObjectsIngested"]
    if data.get("ObjectsFailed") is not None:
        out["objects_failed"] = data["ObjectsFailed"]
    return out
