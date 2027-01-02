"""Generated from Smithy shape ``com.amazonaws.frauddetector#FileValidationMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.string


class FileValidationMessage(TypedDict, closed=True):
    title: NotRequired["capo_frauddetector.types.string.string"]
    """<p>The message title.</p>"""
    content: NotRequired["capo_frauddetector.types.string.string"]
    """<p>The message content.</p>"""
    type: NotRequired["capo_frauddetector.types.string.string"]
    """<p>The message type.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FileValidationMessage:
    out: FileValidationMessage = {}  # type: ignore[typeddict-item]
    if data.get("title") is not None:
        out["title"] = data["title"]
    if data.get("content") is not None:
        out["content"] = data["content"]
    if data.get("type") is not None:
        out["type"] = data["type"]
    return out
