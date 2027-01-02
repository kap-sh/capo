"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentTemplateS3LogConfigurationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.s3_bucket_name
    import capo_fis.types.s3_object_key


class ExperimentTemplateS3LogConfigurationInput(TypedDict, closed=True):
    bucket_name: "capo_fis.types.s3_bucket_name.S3BucketName"
    """<p>The name of the destination bucket.</p>"""
    prefix: NotRequired["capo_fis.types.s3_object_key.S3ObjectKey"]
    """<p>The bucket prefix.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ExperimentTemplateS3LogConfigurationInput) -> dict:
    out: dict = {}
    out["bucketName"] = value["bucket_name"]
    if "prefix" in value:
        out["prefix"] = value["prefix"]
    return out
