"""Generated from Smithy shape ``com.amazonaws.glue#S3SourceAdditionalOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.boxed_long


class S3SourceAdditionalOptions(TypedDict, closed=True):
    bounded_size: NotRequired["capo_glue.types.boxed_long.BoxedLong"]
    """<p>Sets the upper limit for the target size of the dataset in bytes that will be processed.</p>"""
    bounded_files: NotRequired["capo_glue.types.boxed_long.BoxedLong"]
    """<p>Sets the upper limit for the target number of files that will be processed.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: S3SourceAdditionalOptions) -> dict:
    out: dict = {}
    if "bounded_size" in value:
        out["BoundedSize"] = value["bounded_size"]
    if "bounded_files" in value:
        out["BoundedFiles"] = value["bounded_files"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> S3SourceAdditionalOptions:
    out: S3SourceAdditionalOptions = {}  # type: ignore[typeddict-item]
    if data.get("BoundedSize") is not None:
        out["bounded_size"] = data["BoundedSize"]
    if data.get("BoundedFiles") is not None:
        out["bounded_files"] = data["BoundedFiles"]
    return out
