"""Generated from Smithy shape ``com.amazonaws.support#DescribeAttachmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_support.types.attachment


class DescribeAttachmentResponse(TypedDict, closed=True):
    attachment: NotRequired["capo_support.types.attachment.Attachment"]
    """<p>This object includes the attachment content and file name.</p> <p>In the previous response syntax, the value for the <code>data</code> parameter appears as <code>blob</code>, which is represented as a base64-encoded string. The value for <code>fileName</code> is the name of the attachment, such as <code>troubleshoot-screenshot.png</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeAttachmentResponse:
    out: DescribeAttachmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("attachment") is not None:
        import capo_support.types.attachment

        out["attachment"] = capo_support.types.attachment._deserialize_aws_json_1_1(
            data["attachment"]
        )
    return out
