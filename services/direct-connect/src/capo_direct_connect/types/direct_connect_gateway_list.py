"""Generated from Smithy shape ``com.amazonaws.directconnect#DirectConnectGatewayList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_direct_connect.types.direct_connect_gateway

DirectConnectGatewayList: TypeAlias = list[
    "capo_direct_connect.types.direct_connect_gateway.DirectConnectGateway"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DirectConnectGatewayList:
    import capo_direct_connect.types.direct_connect_gateway

    out: DirectConnectGatewayList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_direct_connect.types.direct_connect_gateway._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> DirectConnectGatewayList:
    import capo_direct_connect.types.direct_connect_gateway

    out: DirectConnectGatewayList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_direct_connect.types.direct_connect_gateway._deserialize_cbor(item)
        )
    return out
