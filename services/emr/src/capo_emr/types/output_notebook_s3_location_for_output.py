"""Generated from Smithy shape ``com.amazonaws.emr#OutputNotebookS3LocationForOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.uri_string
    import capo_emr.types.xml_string_max_len256


class OutputNotebookS3LocationForOutput(TypedDict, closed=True):
    bucket: NotRequired["capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"]
    """<p>The Amazon S3 bucket that stores the notebook execution output.</p>"""
    key: NotRequired["capo_emr.types.uri_string.UriString"]
    """<p>The key to the Amazon S3 location that stores the notebook execution output.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> OutputNotebookS3LocationForOutput:
    out: OutputNotebookS3LocationForOutput = {}  # type: ignore[typeddict-item]
    if data.get("Bucket") is not None:
        out["bucket"] = data["Bucket"]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    return out
