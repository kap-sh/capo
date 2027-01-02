"""Generated from Smithy shape ``com.amazonaws.networkmanager#DirectConnectGatewayAttachment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.attachment
    import capo_networkmanager.types.direct_connect_gateway_arn


class DirectConnectGatewayAttachment(TypedDict, closed=True):
    attachment: NotRequired["capo_networkmanager.types.attachment.Attachment"]
    direct_connect_gateway_arn: NotRequired[
        "capo_networkmanager.types.direct_connect_gateway_arn.DirectConnectGatewayArn"
    ]
    """<p>The Direct Connect gateway attachment ARN.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DirectConnectGatewayAttachment:
    out: DirectConnectGatewayAttachment = {}  # type: ignore[typeddict-item]
    if data.get("Attachment") is not None:
        import capo_networkmanager.types.attachment

        out["attachment"] = capo_networkmanager.types.attachment._deserialize_json(
            data["Attachment"]
        )
    if data.get("DirectConnectGatewayArn") is not None:
        out["direct_connect_gateway_arn"] = data["DirectConnectGatewayArn"]
    return out
