"""Generated from Smithy shape ``com.amazonaws.workspacesthinclient#ListSoftwareSetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces_thin_client.types.pagination_token
    import capo_workspaces_thin_client.types.software_set_list


class ListSoftwareSetsResponse(TypedDict, closed=True):
    software_sets: NotRequired[
        "capo_workspaces_thin_client.types.software_set_list.SoftwareSetList"
    ]
    """<p>Describes software sets.</p>"""
    next_token: NotRequired[
        "capo_workspaces_thin_client.types.pagination_token.PaginationToken"
    ]
    """<p>If <code>nextToken</code> is returned, there are more results available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an <i>HTTP 400 InvalidToken error</i>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSoftwareSetsResponse:
    out: ListSoftwareSetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("softwareSets") is not None:
        import capo_workspaces_thin_client.types.software_set_list

        out["software_sets"] = (
            capo_workspaces_thin_client.types.software_set_list._deserialize_json(
                data["softwareSets"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
