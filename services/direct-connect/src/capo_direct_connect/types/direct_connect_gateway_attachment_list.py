"""Generated from Smithy shape ``com.amazonaws.directconnect#DirectConnectGatewayAttachmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_direct_connect.types.direct_connect_gateway_attachment

DirectConnectGatewayAttachmentList: TypeAlias = list[
    "capo_direct_connect.types.direct_connect_gateway_attachment.DirectConnectGatewayAttachment"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DirectConnectGatewayAttachmentList:
    import capo_direct_connect.types.direct_connect_gateway_attachment

    out: DirectConnectGatewayAttachmentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_direct_connect.types.direct_connect_gateway_attachment._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> DirectConnectGatewayAttachmentList:
    import capo_direct_connect.types.direct_connect_gateway_attachment

    out: DirectConnectGatewayAttachmentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_direct_connect.types.direct_connect_gateway_attachment._deserialize_cbor(
                item
            )
        )
    return out
