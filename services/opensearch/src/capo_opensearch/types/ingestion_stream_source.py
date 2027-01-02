"""Generated from Smithy shape ``com.amazonaws.opensearch#IngestionStreamSource``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_opensearch.errors import DeserializationError

if TYPE_CHECKING:
    import capo_opensearch.types.ingestion_stream_s3_source


class IngestionStreamSource(TypedDict, closed=True):
    s3: "capo_opensearch.types.ingestion_stream_s3_source.IngestionStreamS3Source"
    """<p>The Amazon S3 source configuration for the ingestion stream.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IngestionStreamSource) -> dict:
    out: dict = {}
    import capo_opensearch.types.ingestion_stream_s3_source

    out["S3"] = capo_opensearch.types.ingestion_stream_s3_source._serialize_json(
        value["s3"]
    )
    return out


def _deserialize_json(data: dict) -> IngestionStreamSource:
    out: IngestionStreamSource = {}  # type: ignore[typeddict-item]
    if data.get("S3") is not None:
        import capo_opensearch.types.ingestion_stream_s3_source

        out["s3"] = capo_opensearch.types.ingestion_stream_s3_source._deserialize_json(
            data["S3"]
        )
    else:
        raise DeserializationError("IngestionStreamSource.s3 required")
    return out
