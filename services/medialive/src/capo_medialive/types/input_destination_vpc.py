"""Generated from Smithy shape ``com.amazonaws.medialive#InputDestinationVpc``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class InputDestinationVpc(TypedDict, closed=True):
    availability_zone: NotRequired["capo_medialive.types.__string.__string"]
    """The availability zone of the Input destination."""
    network_interface_id: NotRequired["capo_medialive.types.__string.__string"]
    """The network interface ID of the Input destination in the VPC."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InputDestinationVpc:
    out: InputDestinationVpc = {}  # type: ignore[typeddict-item]
    if data.get("availabilityZone") is not None:
        out["availability_zone"] = data["availabilityZone"]
    if data.get("networkInterfaceId") is not None:
        out["network_interface_id"] = data["networkInterfaceId"]
    return out
