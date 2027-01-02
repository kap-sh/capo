"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#IngestionStreamSource``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_opensearchserverless.errors import DeserializationError

if TYPE_CHECKING:
    import capo_opensearchserverless.types.ingestion_stream_s3_source


class IngestionStreamSource(TypedDict, closed=True):
    s3: "capo_opensearchserverless.types.ingestion_stream_s3_source.IngestionStreamS3Source"
    """<p>The Amazon S3 source configuration for the ingestion stream.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: IngestionStreamSource) -> dict:
    out: dict = {}
    import capo_opensearchserverless.types.ingestion_stream_s3_source

    out["s3"] = (
        capo_opensearchserverless.types.ingestion_stream_s3_source._serialize_aws_json_1_0(
            value["s3"]
        )
    )
    return out


def _deserialize_aws_json_1_0(data: dict) -> IngestionStreamSource:
    out: IngestionStreamSource = {}  # type: ignore[typeddict-item]
    if data.get("s3") is not None:
        import capo_opensearchserverless.types.ingestion_stream_s3_source

        out["s3"] = (
            capo_opensearchserverless.types.ingestion_stream_s3_source._deserialize_aws_json_1_0(
                data["s3"]
            )
        )
    else:
        raise DeserializationError("IngestionStreamSource.s3 required")
    return out
