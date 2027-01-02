"""Generated from Smithy shape ``com.amazonaws.glue#ExportLabelsTaskRunProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.uri_string


class ExportLabelsTaskRunProperties(TypedDict, closed=True):
    output_s3_path: NotRequired["capo_glue.types.uri_string.UriString"]
    """<p>The Amazon Simple Storage Service (Amazon S3) path where you will export the labels.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ExportLabelsTaskRunProperties:
    out: ExportLabelsTaskRunProperties = {}  # type: ignore[typeddict-item]
    if data.get("OutputS3Path") is not None:
        out["output_s3_path"] = data["OutputS3Path"]
    return out
