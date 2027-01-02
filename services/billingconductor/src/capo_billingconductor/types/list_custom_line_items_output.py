"""Generated from Smithy shape ``com.amazonaws.billingconductor#ListCustomLineItemsOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_billingconductor.types.custom_line_item_list
    import capo_billingconductor.types.token


class ListCustomLineItemsOutput(TypedDict, closed=True):
    custom_line_items: NotRequired[
        "capo_billingconductor.types.custom_line_item_list.CustomLineItemList"
    ]
    """<p> A list of <code>FreeFormLineItemListElements</code> received. </p>"""
    next_token: NotRequired["capo_billingconductor.types.token.Token"]
    """<p> The pagination token that's used on subsequent calls to get custom line items (FFLIs). </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCustomLineItemsOutput:
    out: ListCustomLineItemsOutput = {}  # type: ignore[typeddict-item]
    if data.get("CustomLineItems") is not None:
        import capo_billingconductor.types.custom_line_item_list

        out["custom_line_items"] = (
            capo_billingconductor.types.custom_line_item_list._deserialize_json(
                data["CustomLineItems"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def _redact_sensitive(value: ListCustomLineItemsOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "custom_line_items" in value:
        import capo_billingconductor.types.custom_line_item_list

        out["custom_line_items"] = (
            capo_billingconductor.types.custom_line_item_list._redact_sensitive(
                value["custom_line_items"]
            )
        )
    return out
