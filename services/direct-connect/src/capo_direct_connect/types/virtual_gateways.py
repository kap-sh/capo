"""Generated from Smithy shape ``com.amazonaws.directconnect#VirtualGateways``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_direct_connect.types.virtual_gateway_list


class VirtualGateways(TypedDict, closed=True):
    virtual_gateways: NotRequired[
        "capo_direct_connect.types.virtual_gateway_list.VirtualGatewayList"
    ]
    """<p>The virtual private gateways.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> VirtualGateways:
    out: VirtualGateways = {}  # type: ignore[typeddict-item]
    if data.get("virtualGateways") is not None:
        import capo_direct_connect.types.virtual_gateway_list

        out["virtual_gateways"] = (
            capo_direct_connect.types.virtual_gateway_list._deserialize_aws_json_1_1(
                data["virtualGateways"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> VirtualGateways:
    out: VirtualGateways = {}  # type: ignore[typeddict-item]
    if data.get("virtualGateways") is not None:
        import capo_direct_connect.types.virtual_gateway_list

        out["virtual_gateways"] = (
            capo_direct_connect.types.virtual_gateway_list._deserialize_cbor(
                data["virtualGateways"]
            )
        )
    return out
