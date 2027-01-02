"""Generated from Smithy shape ``com.amazonaws.synthetics#ListGroupResourcesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_synthetics.types.pagination_token
    import capo_synthetics.types.string_list


class ListGroupResourcesResponse(TypedDict, closed=True):
    resources: NotRequired["capo_synthetics.types.string_list.StringList"]
    """<p>An array of ARNs. These ARNs are for the canaries that are associated with the group.</p>"""
    next_token: NotRequired["capo_synthetics.types.pagination_token.PaginationToken"]
    """<p>A token that indicates that there is more data available. You can use this token in a subsequent <code>ListGroupResources</code> operation to retrieve the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListGroupResourcesResponse:
    out: ListGroupResourcesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Resources") is not None:
        import capo_synthetics.types.string_list

        out["resources"] = capo_synthetics.types.string_list._deserialize_json(
            data["Resources"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
