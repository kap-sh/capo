"""Generated from Smithy shape ``com.amazonaws.evs#NetworkInterface``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_evs.types.network_interface_id


class NetworkInterface(TypedDict, closed=True):
    network_interface_id: NotRequired[
        "capo_evs.types.network_interface_id.NetworkInterfaceId"
    ]
    """<p>The unique ID of the elastic network interface.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> NetworkInterface:
    out: NetworkInterface = {}  # type: ignore[typeddict-item]
    if data.get("networkInterfaceId") is not None:
        out["network_interface_id"] = data["networkInterfaceId"]
    return out
