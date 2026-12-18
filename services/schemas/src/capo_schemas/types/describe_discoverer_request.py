"""Generated from Smithy shape ``com.amazonaws.schemas#DescribeDiscovererRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_schemas.types.__string


class DescribeDiscovererRequest(TypedDict, closed=True):
    discoverer_id: "capo_schemas.types.__string.__string"
    """<p>The ID of the discoverer.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeDiscovererRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeDiscovererRequest:
    out: DescribeDiscovererRequest = {}  # type: ignore[typeddict-item]
    if data.get("DiscovererId") is not None:
        out["discoverer_id"] = data["DiscovererId"]
    else:
        out["discoverer_id"] = ""
    return out
