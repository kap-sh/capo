"""Generated from Smithy shape ``com.amazonaws.vpclattice#IpResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.ip_address


class IpResource(TypedDict, closed=True):
    ip_address: NotRequired["capo_vpc_lattice.types.ip_address.IpAddress"]
    """<p>The IP address of the IP resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IpResource) -> dict:
    out: dict = {}
    if "ip_address" in value:
        out["ipAddress"] = value["ip_address"]
    return out


def _deserialize_json(data: dict) -> IpResource:
    out: IpResource = {}  # type: ignore[typeddict-item]
    if data.get("ipAddress") is not None:
        out["ip_address"] = data["ipAddress"]
    return out
