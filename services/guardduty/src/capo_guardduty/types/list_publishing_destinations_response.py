"""Generated from Smithy shape ``com.amazonaws.guardduty#ListPublishingDestinationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.destinations
    import capo_guardduty.types.string


class ListPublishingDestinationsResponse(TypedDict, closed=True):
    destinations: NotRequired["capo_guardduty.types.destinations.Destinations"]
    """<p>A <code>Destinations</code> object that includes information about each publishing destination returned.</p>"""
    next_token: NotRequired["capo_guardduty.types.string.String"]
    """<p>A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. For subsequent calls, use the <code>NextToken</code> value returned from the previous request to continue listing results after the first page.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPublishingDestinationsResponse:
    out: ListPublishingDestinationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("destinations") is not None:
        import capo_guardduty.types.destinations

        out["destinations"] = capo_guardduty.types.destinations._deserialize_json(
            data["destinations"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
