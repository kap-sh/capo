"""Generated from Smithy shape ``com.amazonaws.greengrass#ConnectivityInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__integer
    import capo_greengrass.types.__string


class ConnectivityInfo(TypedDict, closed=True):
    host_address: NotRequired["capo_greengrass.types.__string.__string"]
    """The endpoint for the Greengrass core. Can be an IP address or DNS."""
    id: NotRequired["capo_greengrass.types.__string.__string"]
    """The ID of the connectivity information."""
    metadata: NotRequired["capo_greengrass.types.__string.__string"]
    """Metadata for this endpoint."""
    port_number: NotRequired["capo_greengrass.types.__integer.__integer"]
    """The port of the Greengrass core. Usually 8883."""


# --- restJson1 ser/de ---
def _serialize_json(value: ConnectivityInfo) -> dict:
    out: dict = {}
    if "host_address" in value:
        out["HostAddress"] = value["host_address"]
    if "id" in value:
        out["Id"] = value["id"]
    if "metadata" in value:
        out["Metadata"] = value["metadata"]
    if "port_number" in value:
        out["PortNumber"] = value["port_number"]
    return out


def _deserialize_json(data: dict) -> ConnectivityInfo:
    out: ConnectivityInfo = {}  # type: ignore[typeddict-item]
    if data.get("HostAddress") is not None:
        out["host_address"] = data["HostAddress"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Metadata") is not None:
        out["metadata"] = data["Metadata"]
    if data.get("PortNumber") is not None:
        out["port_number"] = data["PortNumber"]
    return out
