"""Generated from Smithy shape ``com.amazonaws.mediatailor#ListPrefetchSchedulesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__list_of_prefetch_schedule
    import capo_mediatailor.types.__string


class ListPrefetchSchedulesResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_mediatailor.types.__list_of_prefetch_schedule.__listOfPrefetchSchedule"
    ]
    """<p>Lists the prefetch schedules. An empty <code>Items</code> list doesn't mean there aren't more items to fetch, just that that page was empty.</p>"""
    next_token: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>Pagination token returned by the list request when results exceed the maximum allowed. Use the token to fetch the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPrefetchSchedulesResponse:
    out: ListPrefetchSchedulesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_mediatailor.types.__list_of_prefetch_schedule

        out["items"] = (
            capo_mediatailor.types.__list_of_prefetch_schedule._deserialize_json(
                data["Items"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
