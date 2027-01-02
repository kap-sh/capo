"""Generated from Smithy shape ``com.amazonaws.schemas#ListDiscoverersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_schemas.types.__list_of_discoverer_summary
    import capo_schemas.types.__string


class ListDiscoverersResponse(TypedDict, closed=True):
    discoverers: NotRequired[
        "capo_schemas.types.__list_of_discoverer_summary.__listOfDiscovererSummary"
    ]
    """<p>An array of DiscovererSummary information.</p>"""
    next_token: NotRequired["capo_schemas.types.__string.__string"]
    """<p>The token that specifies the next page of results to return. To request the first page, leave NextToken empty. The token will expire in 24 hours, and cannot be shared with other accounts.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDiscoverersResponse:
    out: ListDiscoverersResponse = {}  # type: ignore[typeddict-item]
    if data.get("Discoverers") is not None:
        import capo_schemas.types.__list_of_discoverer_summary

        out["discoverers"] = (
            capo_schemas.types.__list_of_discoverer_summary._deserialize_json(
                data["Discoverers"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
