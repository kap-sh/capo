"""Generated from Smithy shape ``com.amazonaws.securityhub#IpFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class IpFilter(TypedDict, closed=True):
    cidr: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>A finding's CIDR value.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IpFilter) -> dict:
    out: dict = {}
    if "cidr" in value:
        out["Cidr"] = value["cidr"]
    return out


def _deserialize_json(data: dict) -> IpFilter:
    out: IpFilter = {}  # type: ignore[typeddict-item]
    if data.get("Cidr") is not None:
        out["cidr"] = data["Cidr"]
    return out
