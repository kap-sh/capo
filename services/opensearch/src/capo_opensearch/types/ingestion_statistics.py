"""Generated from Smithy shape ``com.amazonaws.opensearch#IngestionStatistics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.ingestion_s3_statistics


class IngestionStatistics(TypedDict, closed=True):
    s3: NotRequired[
        "capo_opensearch.types.ingestion_s3_statistics.IngestionS3Statistics"
    ]
    """<p>Processing statistics for the Amazon S3 source.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IngestionStatistics:
    out: IngestionStatistics = {}  # type: ignore[typeddict-item]
    if data.get("S3") is not None:
        import capo_opensearch.types.ingestion_s3_statistics

        out["s3"] = capo_opensearch.types.ingestion_s3_statistics._deserialize_json(
            data["S3"]
        )
    return out
