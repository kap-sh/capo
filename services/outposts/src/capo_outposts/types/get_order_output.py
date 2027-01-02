"""Generated from Smithy shape ``com.amazonaws.outposts#GetOrderOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.order


class GetOrderOutput(TypedDict, closed=True):
    order: NotRequired["capo_outposts.types.order.Order"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetOrderOutput:
    out: GetOrderOutput = {}  # type: ignore[typeddict-item]
    if data.get("Order") is not None:
        import capo_outposts.types.order

        out["order"] = capo_outposts.types.order._deserialize_json(data["Order"])
    return out
