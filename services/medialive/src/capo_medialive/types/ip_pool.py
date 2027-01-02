"""Generated from Smithy shape ``com.amazonaws.medialive#IpPool``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class IpPool(TypedDict, closed=True):
    cidr: NotRequired["capo_medialive.types.__string.__string"]
    """A CIDR block of IP addresses that are reserved for MediaLive Anywhere."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IpPool:
    out: IpPool = {}  # type: ignore[typeddict-item]
    if data.get("cidr") is not None:
        out["cidr"] = data["cidr"]
    return out
