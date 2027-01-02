"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentReportConfigurationOutputsS3Configuration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.report_configuration_s3_output_prefix
    import capo_fis.types.s3_bucket_name


class ExperimentReportConfigurationOutputsS3Configuration(TypedDict, closed=True):
    bucket_name: NotRequired["capo_fis.types.s3_bucket_name.S3BucketName"]
    """<p>The name of the S3 bucket where the experiment report will be stored.</p>"""
    prefix: NotRequired[
        "capo_fis.types.report_configuration_s3_output_prefix.ReportConfigurationS3OutputPrefix"
    ]
    """<p>The prefix of the S3 bucket where the experiment report will be stored.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(
    data: dict,
) -> ExperimentReportConfigurationOutputsS3Configuration:
    out: ExperimentReportConfigurationOutputsS3Configuration = {}  # type: ignore[typeddict-item]
    if data.get("bucketName") is not None:
        out["bucket_name"] = data["bucketName"]
    if data.get("prefix") is not None:
        out["prefix"] = data["prefix"]
    return out
