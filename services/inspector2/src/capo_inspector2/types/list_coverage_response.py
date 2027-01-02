"""Generated from Smithy shape ``com.amazonaws.inspector2#ListCoverageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.covered_resources
    import capo_inspector2.types.next_token


class ListCoverageResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_inspector2.types.next_token.NextToken"]
    """<p>A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. For subsequent calls, use the <code>NextToken</code> value returned from the previous request to continue listing results after the first page.</p>"""
    covered_resources: NotRequired[
        "capo_inspector2.types.covered_resources.CoveredResources"
    ]
    """<p>An object that contains details on the covered resources in your environment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCoverageResponse:
    out: ListCoverageResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("coveredResources") is not None:
        import capo_inspector2.types.covered_resources

        out["covered_resources"] = (
            capo_inspector2.types.covered_resources._deserialize_json(
                data["coveredResources"]
            )
        )
    return out
