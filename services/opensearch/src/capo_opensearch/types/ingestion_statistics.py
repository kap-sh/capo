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
def serialize_json(value: IngestionStatistics) -> dict:
    out: dict = {}
    if "s3" in value:
        import capo_opensearch.types.ingestion_s3_statistics

        out["S3"] = capo_opensearch.types.ingestion_s3_statistics.serialize_json(
            value["s3"]
        )
    return out


def deserialize_json(data: dict) -> IngestionStatistics:
    out: IngestionStatistics = {}  # type: ignore[typeddict-item]
    if data.get("S3") is not None:
        import capo_opensearch.types.ingestion_s3_statistics

        out["s3"] = capo_opensearch.types.ingestion_s3_statistics.deserialize_json(
            data["S3"]
        )
    return out
