"""Generated from Smithy shape ``com.amazonaws.mediaconnect#BatchGetRouterNetworkInterfaceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.router_network_interface_arn_list


class BatchGetRouterNetworkInterfaceRequest(TypedDict, closed=True):
    arns: "capo_mediaconnect.types.router_network_interface_arn_list.RouterNetworkInterfaceArnList"
    """<p>The Amazon Resource Names (ARNs) of the router network interfaces you want to retrieve information about.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetRouterNetworkInterfaceRequest) -> dict:
    out: dict = {}
    return out
