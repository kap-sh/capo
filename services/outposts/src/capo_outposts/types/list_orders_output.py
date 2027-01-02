"""Generated from Smithy shape ``com.amazonaws.outposts#ListOrdersOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.order_summary_list_definition
    import capo_outposts.types.token


class ListOrdersOutput(TypedDict, closed=True):
    orders: NotRequired[
        "capo_outposts.types.order_summary_list_definition.OrderSummaryListDefinition"
    ]
    """<p> Information about the orders. </p>"""
    next_token: NotRequired["capo_outposts.types.token.Token"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListOrdersOutput:
    out: ListOrdersOutput = {}  # type: ignore[typeddict-item]
    if data.get("Orders") is not None:
        import capo_outposts.types.order_summary_list_definition

        out["orders"] = (
            capo_outposts.types.order_summary_list_definition._deserialize_json(
                data["Orders"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
