"""Generated from Smithy shape ``com.amazonaws.networkmanager#UpdateVpcAttachmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.vpc_attachment


class UpdateVpcAttachmentResponse(TypedDict, closed=True):
    vpc_attachment: NotRequired[
        "capo_networkmanager.types.vpc_attachment.VpcAttachment"
    ]
    """<p>Describes the updated VPC attachment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateVpcAttachmentResponse:
    out: UpdateVpcAttachmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("VpcAttachment") is not None:
        import capo_networkmanager.types.vpc_attachment

        out["vpc_attachment"] = (
            capo_networkmanager.types.vpc_attachment._deserialize_json(
                data["VpcAttachment"]
            )
        )
    return out
