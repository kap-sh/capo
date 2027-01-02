"""Generated from Smithy shape ``com.amazonaws.mediatailor#ListAlertsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__list_of_alert
    import capo_mediatailor.types.__string


class ListAlertsResponse(TypedDict, closed=True):
    items: NotRequired["capo_mediatailor.types.__list_of_alert.__listOfAlert"]
    """<p>A list of alerts that are associated with this resource.</p>"""
    next_token: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>Pagination token returned by the list request when results exceed the maximum allowed. Use the token to fetch the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAlertsResponse:
    out: ListAlertsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_mediatailor.types.__list_of_alert

        out["items"] = capo_mediatailor.types.__list_of_alert._deserialize_json(
            data["Items"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
