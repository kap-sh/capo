"""Generated from Smithy shape ``com.amazonaws.outposts#GetOrderInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.order_id


class GetOrderInput(TypedDict, closed=True):
    order_id: "capo_outposts.types.order_id.OrderId"
    """<p>The ID of the order.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetOrderInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetOrderInput:
    out: GetOrderInput = {}  # type: ignore[typeddict-item]
    if data.get("OrderId") is not None:
        out["order_id"] = data["OrderId"]
    else:
        out["order_id"] = ""
    return out
