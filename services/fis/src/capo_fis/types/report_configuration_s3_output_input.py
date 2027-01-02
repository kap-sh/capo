"""Generated from Smithy shape ``com.amazonaws.fis#ReportConfigurationS3OutputInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.report_configuration_s3_output_prefix
    import capo_fis.types.s3_bucket_name


class ReportConfigurationS3OutputInput(TypedDict, closed=True):
    bucket_name: NotRequired["capo_fis.types.s3_bucket_name.S3BucketName"]
    """<p>The name of the S3 bucket where the experiment report will be stored.</p>"""
    prefix: NotRequired[
        "capo_fis.types.report_configuration_s3_output_prefix.ReportConfigurationS3OutputPrefix"
    ]
    """<p>The prefix of the S3 bucket where the experiment report will be stored.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ReportConfigurationS3OutputInput) -> dict:
    out: dict = {}
    if "bucket_name" in value:
        out["bucketName"] = value["bucket_name"]
    if "prefix" in value:
        out["prefix"] = value["prefix"]
    return out
