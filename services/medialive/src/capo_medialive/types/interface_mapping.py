"""Generated from Smithy shape ``com.amazonaws.medialive#InterfaceMapping``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class InterfaceMapping(TypedDict, closed=True):
    logical_interface_name: NotRequired["capo_medialive.types.__string.__string"]
    """The logical name for one interface (on every Node) that handles a specific type of traffic. We recommend that the name hints at the physical interface it applies to. For example, it could refer to the traffic that the physical interface handles. For example, my-Inputs-Interface."""
    network_id: NotRequired["capo_medialive.types.__string.__string"]
    """The ID of the network that you want to connect to the specified logicalInterfaceName."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InterfaceMapping:
    out: InterfaceMapping = {}  # type: ignore[typeddict-item]
    if data.get("logicalInterfaceName") is not None:
        out["logical_interface_name"] = data["logicalInterfaceName"]
    if data.get("networkId") is not None:
        out["network_id"] = data["networkId"]
    return out
