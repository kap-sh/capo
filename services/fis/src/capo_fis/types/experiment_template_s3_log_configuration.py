"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentTemplateS3LogConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.s3_bucket_name
    import capo_fis.types.s3_object_key


class ExperimentTemplateS3LogConfiguration(TypedDict, closed=True):
    bucket_name: NotRequired["capo_fis.types.s3_bucket_name.S3BucketName"]
    """<p>The name of the destination bucket.</p>"""
    prefix: NotRequired["capo_fis.types.s3_object_key.S3ObjectKey"]
    """<p>The bucket prefix.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExperimentTemplateS3LogConfiguration:
    out: ExperimentTemplateS3LogConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("bucketName") is not None:
        out["bucket_name"] = data["bucketName"]
    if data.get("prefix") is not None:
        out["prefix"] = data["prefix"]
    return out
