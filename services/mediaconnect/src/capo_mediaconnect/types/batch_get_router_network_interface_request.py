"""Generated from Smithy shape ``com.amazonaws.mediaconnect#BatchGetRouterNetworkInterfaceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.router_network_interface_arn_list


class BatchGetRouterNetworkInterfaceRequest(TypedDict, closed=True):
    arns: "capo_mediaconnect.types.router_network_interface_arn_list.RouterNetworkInterfaceArnList"
    """<p>The Amazon Resource Names (ARNs) of the router network interfaces you want to retrieve information about.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: BatchGetRouterNetworkInterfaceRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> BatchGetRouterNetworkInterfaceRequest:
    out: BatchGetRouterNetworkInterfaceRequest = {}  # type: ignore[typeddict-item]
    if data.get("Arns") is not None:
        import capo_mediaconnect.types.router_network_interface_arn_list

        out["arns"] = (
            capo_mediaconnect.types.router_network_interface_arn_list.deserialize_json(
                data["Arns"]
            )
        )
    else:
        out["arns"] = []
    return out
