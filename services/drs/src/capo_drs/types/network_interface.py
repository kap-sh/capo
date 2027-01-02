"""Generated from Smithy shape ``com.amazonaws.drs#NetworkInterface``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.bounded_string
    import capo_drs.types.i_ps_list


class NetworkInterface(TypedDict, closed=True):
    mac_address: NotRequired["capo_drs.types.bounded_string.BoundedString"]
    """<p>The MAC address of the network interface.</p>"""
    ips: NotRequired["capo_drs.types.i_ps_list.IPsList"]
    """<p>Network interface IPs.</p>"""
    is_primary: NotRequired["bool"]
    """<p>Whether this is the primary network interface.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NetworkInterface:
    out: NetworkInterface = {}  # type: ignore[typeddict-item]
    if data.get("macAddress") is not None:
        out["mac_address"] = data["macAddress"]
    if data.get("ips") is not None:
        import capo_drs.types.i_ps_list

        out["ips"] = capo_drs.types.i_ps_list._deserialize_json(data["ips"])
    if data.get("isPrimary") is not None:
        out["is_primary"] = data["isPrimary"]
    return out
