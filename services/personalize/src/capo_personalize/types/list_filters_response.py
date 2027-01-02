"""Generated from Smithy shape ``com.amazonaws.personalize#ListFiltersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.filters
    import capo_personalize.types.next_token


class ListFiltersResponse(TypedDict, closed=True):
    filters: NotRequired["capo_personalize.types.filters.Filters"]
    """<p>A list of returned filters.</p>"""
    next_token: NotRequired["capo_personalize.types.next_token.NextToken"]
    """<p>A token for getting the next set of filters (if they exist).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListFiltersResponse:
    out: ListFiltersResponse = {}  # type: ignore[typeddict-item]
    if data.get("Filters") is not None:
        import capo_personalize.types.filters

        out["filters"] = capo_personalize.types.filters._deserialize_aws_json_1_1(
            data["Filters"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
