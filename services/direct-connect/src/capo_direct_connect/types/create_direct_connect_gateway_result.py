"""Generated from Smithy shape ``com.amazonaws.directconnect#CreateDirectConnectGatewayResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_direct_connect.types.direct_connect_gateway


class CreateDirectConnectGatewayResult(TypedDict, closed=True):
    direct_connect_gateway: NotRequired[
        "capo_direct_connect.types.direct_connect_gateway.DirectConnectGateway"
    ]
    """<p>The Direct Connect gateway.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateDirectConnectGatewayResult:
    out: CreateDirectConnectGatewayResult = {}  # type: ignore[typeddict-item]
    if data.get("directConnectGateway") is not None:
        import capo_direct_connect.types.direct_connect_gateway

        out["direct_connect_gateway"] = (
            capo_direct_connect.types.direct_connect_gateway._deserialize_aws_json_1_1(
                data["directConnectGateway"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CreateDirectConnectGatewayResult:
    out: CreateDirectConnectGatewayResult = {}  # type: ignore[typeddict-item]
    if data.get("directConnectGateway") is not None:
        import capo_direct_connect.types.direct_connect_gateway

        out["direct_connect_gateway"] = (
            capo_direct_connect.types.direct_connect_gateway._deserialize_cbor(
                data["directConnectGateway"]
            )
        )
    return out
