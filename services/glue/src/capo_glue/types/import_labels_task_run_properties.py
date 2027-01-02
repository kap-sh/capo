"""Generated from Smithy shape ``com.amazonaws.glue#ImportLabelsTaskRunProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.replace_boolean
    import capo_glue.types.uri_string


class ImportLabelsTaskRunProperties(TypedDict, closed=True):
    input_s3_path: NotRequired["capo_glue.types.uri_string.UriString"]
    """<p>The Amazon Simple Storage Service (Amazon S3) path from where you will import the labels.</p>"""
    replace: "capo_glue.types.replace_boolean.ReplaceBoolean"
    """<p>Indicates whether to overwrite your existing labels.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ImportLabelsTaskRunProperties:
    out: ImportLabelsTaskRunProperties = {}  # type: ignore[typeddict-item]
    if data.get("InputS3Path") is not None:
        out["input_s3_path"] = data["InputS3Path"]
    if data.get("Replace") is not None:
        out["replace"] = data["Replace"]
    else:
        out["replace"] = False
    return out
