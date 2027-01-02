"""Generated from Smithy shape ``com.amazonaws.networkmanager#UpdateDirectConnectGatewayAttachmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.direct_connect_gateway_attachment


class UpdateDirectConnectGatewayAttachmentResponse(TypedDict, closed=True):
    direct_connect_gateway_attachment: NotRequired[
        "capo_networkmanager.types.direct_connect_gateway_attachment.DirectConnectGatewayAttachment"
    ]
    """<p>Returns details of the Direct Connect gateway attachment with the updated edge locations.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateDirectConnectGatewayAttachmentResponse:
    out: UpdateDirectConnectGatewayAttachmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("DirectConnectGatewayAttachment") is not None:
        import capo_networkmanager.types.direct_connect_gateway_attachment

        out["direct_connect_gateway_attachment"] = (
            capo_networkmanager.types.direct_connect_gateway_attachment._deserialize_json(
                data["DirectConnectGatewayAttachment"]
            )
        )
    return out
