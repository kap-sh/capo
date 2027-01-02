"""Generated from Smithy shape ``com.amazonaws.networkmanager#NetworkResourceCount``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.constrained_string
    import capo_networkmanager.types.integer


class NetworkResourceCount(TypedDict, closed=True):
    resource_type: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The resource type.</p>"""
    count: NotRequired["capo_networkmanager.types.integer.Integer"]
    """<p>The resource count.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NetworkResourceCount:
    out: NetworkResourceCount = {}  # type: ignore[typeddict-item]
    if data.get("ResourceType") is not None:
        out["resource_type"] = data["ResourceType"]
    if data.get("Count") is not None:
        out["count"] = data["Count"]
    return out
