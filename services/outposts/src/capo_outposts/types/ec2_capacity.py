"""Generated from Smithy shape ``com.amazonaws.outposts#EC2Capacity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.family
    import capo_outposts.types.max_size
    import capo_outposts.types.quantity


class EC2Capacity(TypedDict, closed=True):
    family: NotRequired["capo_outposts.types.family.Family"]
    """<p> The family of the EC2 capacity. </p>"""
    max_size: NotRequired["capo_outposts.types.max_size.MaxSize"]
    """<p> The maximum size of the EC2 capacity. </p>"""
    quantity: NotRequired["capo_outposts.types.quantity.Quantity"]
    """<p> The quantity of the EC2 capacity. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EC2Capacity:
    out: EC2Capacity = {}  # type: ignore[typeddict-item]
    if data.get("Family") is not None:
        out["family"] = data["Family"]
    if data.get("MaxSize") is not None:
        out["max_size"] = data["MaxSize"]
    if data.get("Quantity") is not None:
        out["quantity"] = data["Quantity"]
    return out
