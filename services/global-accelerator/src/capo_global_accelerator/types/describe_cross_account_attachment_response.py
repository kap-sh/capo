"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#DescribeCrossAccountAttachmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_global_accelerator.types.attachment


class DescribeCrossAccountAttachmentResponse(TypedDict, closed=True):
    cross_account_attachment: NotRequired[
        "capo_global_accelerator.types.attachment.Attachment"
    ]
    """<p>Information about the cross-account attachment.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeCrossAccountAttachmentResponse:
    out: DescribeCrossAccountAttachmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("CrossAccountAttachment") is not None:
        import capo_global_accelerator.types.attachment

        out["cross_account_attachment"] = (
            capo_global_accelerator.types.attachment._deserialize_aws_json_1_1(
                data["CrossAccountAttachment"]
            )
        )
    return out
