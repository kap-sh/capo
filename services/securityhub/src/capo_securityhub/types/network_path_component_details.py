"""Generated from Smithy shape ``com.amazonaws.securityhub#NetworkPathComponentDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.port_range_list
    import capo_securityhub.types.string_list


class NetworkPathComponentDetails(TypedDict, closed=True):
    address: NotRequired["capo_securityhub.types.string_list.StringList"]
    """<p>The IP addresses of the destination.</p>"""
    port_ranges: NotRequired["capo_securityhub.types.port_range_list.PortRangeList"]
    """<p>A list of port ranges for the destination.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: NetworkPathComponentDetails) -> dict:
    out: dict = {}
    if "address" in value:
        import capo_securityhub.types.string_list

        out["Address"] = capo_securityhub.types.string_list._serialize_json(
            value["address"]
        )
    if "port_ranges" in value:
        import capo_securityhub.types.port_range_list

        out["PortRanges"] = capo_securityhub.types.port_range_list._serialize_json(
            value["port_ranges"]
        )
    return out


def _deserialize_json(data: dict) -> NetworkPathComponentDetails:
    out: NetworkPathComponentDetails = {}  # type: ignore[typeddict-item]
    if data.get("Address") is not None:
        import capo_securityhub.types.string_list

        out["address"] = capo_securityhub.types.string_list._deserialize_json(
            data["Address"]
        )
    if data.get("PortRanges") is not None:
        import capo_securityhub.types.port_range_list

        out["port_ranges"] = capo_securityhub.types.port_range_list._deserialize_json(
            data["PortRanges"]
        )
    return out
