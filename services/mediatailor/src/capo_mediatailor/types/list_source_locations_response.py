"""Generated from Smithy shape ``com.amazonaws.mediatailor#ListSourceLocationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__list_of_source_location
    import capo_mediatailor.types.__string


class ListSourceLocationsResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_mediatailor.types.__list_of_source_location.__listOfSourceLocation"
    ]
    """<p>A list of source locations.</p>"""
    next_token: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>Pagination token returned by the list request when results exceed the maximum allowed. Use the token to fetch the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSourceLocationsResponse:
    out: ListSourceLocationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_mediatailor.types.__list_of_source_location

        out["items"] = (
            capo_mediatailor.types.__list_of_source_location._deserialize_json(
                data["Items"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
