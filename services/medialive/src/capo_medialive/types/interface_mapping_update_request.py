"""Generated from Smithy shape ``com.amazonaws.medialive#InterfaceMappingUpdateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class InterfaceMappingUpdateRequest(TypedDict, closed=True):
    logical_interface_name: NotRequired["capo_medialive.types.__string.__string"]
    """The logical name for one interface (on every Node) that handles a specific type of traffic. We recommend that the name hints at the physical interface it applies to. For example, it could refer to the traffic that the physical interface handles. For example, my-Inputs-Interface."""
    network_id: NotRequired["capo_medialive.types.__string.__string"]
    """The ID of the network that you want to connect to the specified logicalInterfaceName. You can use the ListNetworks operation to discover all the IDs."""


# --- restJson1 ser/de ---
def _serialize_json(value: InterfaceMappingUpdateRequest) -> dict:
    out: dict = {}
    if "logical_interface_name" in value:
        out["logicalInterfaceName"] = value["logical_interface_name"]
    if "network_id" in value:
        out["networkId"] = value["network_id"]
    return out
