"""Generated from Smithy shape ``com.amazonaws.ecs#AttachmentStateChange``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.string


class AttachmentStateChange(TypedDict, closed=True):
    attachment_arn: "capo_ecs.types.string.String"
    """<p>The Amazon Resource Name (ARN) of the attachment.</p>"""
    status: "capo_ecs.types.string.String"
    """<p>The status of the attachment.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AttachmentStateChange) -> dict:
    out: dict = {}
    out["attachmentArn"] = value["attachment_arn"]
    out["status"] = value["status"]
    return out
