"""Generated from Smithy shape ``com.amazonaws.securityhub#ActionLocalIpDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class ActionLocalIpDetails(TypedDict, closed=True):
    ip_address_v4: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The IP address.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ActionLocalIpDetails) -> dict:
    out: dict = {}
    if "ip_address_v4" in value:
        out["IpAddressV4"] = value["ip_address_v4"]
    return out


def _deserialize_json(data: dict) -> ActionLocalIpDetails:
    out: ActionLocalIpDetails = {}  # type: ignore[typeddict-item]
    if data.get("IpAddressV4") is not None:
        out["ip_address_v4"] = data["IpAddressV4"]
    return out
