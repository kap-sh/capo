"""Generated from Smithy shape ``com.amazonaws.mgn#NetworkInterface``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.bounded_string
    import capo_mgn.types.i_ps_list


class NetworkInterface(TypedDict, closed=True):
    mac_address: NotRequired["capo_mgn.types.bounded_string.BoundedString"]
    """<p>Network interface Mac address.</p>"""
    ips: NotRequired["capo_mgn.types.i_ps_list.IPsList"]
    """<p>Network interface IPs.</p>"""
    is_primary: NotRequired["bool"]
    """<p>Network interface primary IP.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NetworkInterface:
    out: NetworkInterface = {}  # type: ignore[typeddict-item]
    if data.get("macAddress") is not None:
        out["mac_address"] = data["macAddress"]
    if data.get("ips") is not None:
        import capo_mgn.types.i_ps_list

        out["ips"] = capo_mgn.types.i_ps_list._deserialize_json(data["ips"])
    if data.get("isPrimary") is not None:
        out["is_primary"] = data["isPrimary"]
    return out
