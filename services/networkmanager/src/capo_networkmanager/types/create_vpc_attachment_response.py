"""Generated from Smithy shape ``com.amazonaws.networkmanager#CreateVpcAttachmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.vpc_attachment


class CreateVpcAttachmentResponse(TypedDict, closed=True):
    vpc_attachment: NotRequired[
        "capo_networkmanager.types.vpc_attachment.VpcAttachment"
    ]
    """<p>Provides details about the VPC attachment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateVpcAttachmentResponse:
    out: CreateVpcAttachmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("VpcAttachment") is not None:
        import capo_networkmanager.types.vpc_attachment

        out["vpc_attachment"] = (
            capo_networkmanager.types.vpc_attachment._deserialize_json(
                data["VpcAttachment"]
            )
        )
    return out
