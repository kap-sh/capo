"""Generated from Smithy shape ``com.amazonaws.networkmanager#AttachmentError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.attachment_error_code
    import capo_networkmanager.types.resource_arn
    import capo_networkmanager.types.server_side_string


class AttachmentError(TypedDict, closed=True):
    code: NotRequired[
        "capo_networkmanager.types.attachment_error_code.AttachmentErrorCode"
    ]
    """<p>The error code for the attachment request. </p>"""
    message: NotRequired[
        "capo_networkmanager.types.server_side_string.ServerSideString"
    ]
    """<p>The message associated with the error <code>code</code>.</p>"""
    resource_arn: NotRequired["capo_networkmanager.types.resource_arn.ResourceArn"]
    """<p>The ARN of the requested attachment resource.</p>"""
    request_id: NotRequired[
        "capo_networkmanager.types.server_side_string.ServerSideString"
    ]
    """<p>The ID of the attachment request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AttachmentError:
    out: AttachmentError = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        import capo_networkmanager.types.attachment_error_code

        out["code"] = capo_networkmanager.types.attachment_error_code._deserialize_json(
            data["Code"]
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
