"""Generated from Smithy shape ``com.amazonaws.support#Attachment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_support.types.data
    import capo_support.types.file_name


class Attachment(TypedDict, closed=True):
    file_name: NotRequired["capo_support.types.file_name.FileName"]
    """<p>The name of the attachment file.</p>"""
    data: NotRequired["capo_support.types.data.Data"]
    """<p>The content of the attachment file.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Attachment) -> dict:
    out: dict = {}
    if "file_name" in value:
        out["fileName"] = value["file_name"]
    if "data" in value:
        import capo_support.types.data

        out["data"] = capo_support.types.data._serialize_aws_json_1_1(value["data"])
    return out


def _deserialize_aws_json_1_1(data: dict) -> Attachment:
    out: Attachment = {}  # type: ignore[typeddict-item]
    if data.get("fileName") is not None:
        out["file_name"] = data["fileName"]
    if data.get("data") is not None:
        import capo_support.types.data

        out["data"] = capo_support.types.data._deserialize_aws_json_1_1(data["data"])
    return out
