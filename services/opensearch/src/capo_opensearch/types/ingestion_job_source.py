"""Generated from Smithy shape ``com.amazonaws.opensearch#IngestionJobSource``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_opensearch.errors import DeserializationError

if TYPE_CHECKING:
    import capo_opensearch.types.ingestion_job_s3_source


class IngestionJobSource(TypedDict, closed=True):
    s3: "capo_opensearch.types.ingestion_job_s3_source.IngestionJobS3Source"
    """<p>The Amazon S3 source configuration for the ingestion job.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IngestionJobSource) -> dict:
    out: dict = {}
    import capo_opensearch.types.ingestion_job_s3_source

    out["S3"] = capo_opensearch.types.ingestion_job_s3_source._serialize_json(
        value["s3"]
    )
    return out


def _deserialize_json(data: dict) -> IngestionJobSource:
    out: IngestionJobSource = {}  # type: ignore[typeddict-item]
    if data.get("S3") is not None:
        import capo_opensearch.types.ingestion_job_s3_source

        out["s3"] = capo_opensearch.types.ingestion_job_s3_source._deserialize_json(
            data["S3"]
        )
    else:
        raise DeserializationError("IngestionJobSource.s3 required")
    return out
