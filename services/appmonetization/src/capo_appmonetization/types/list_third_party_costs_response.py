"""Generated from Smithy shape ``com.amazonaws.appmonetization#ListThirdPartyCostsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.next_token
    import capo_appmonetization.types.third_party_cost_item_list


class ListThirdPartyCostsResponse(TypedDict, closed=True):
    items: (
        "capo_appmonetization.types.third_party_cost_item_list.ThirdPartyCostItemList"
    )
    """The app's declared third-party costs."""
    next_token: NotRequired["capo_appmonetization.types.next_token.NextToken"]
    """The pagination token; absent when there are no more results."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListThirdPartyCostsResponse:
    out: ListThirdPartyCostsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_appmonetization.types.third_party_cost_item_list

        out["items"] = (
            capo_appmonetization.types.third_party_cost_item_list._deserialize_json(
                data["items"]
            )
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
