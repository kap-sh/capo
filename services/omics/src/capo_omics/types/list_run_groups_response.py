"""Generated from Smithy shape ``com.amazonaws.omics#ListRunGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.run_group_list
    import capo_omics.types.run_group_list_token


class ListRunGroupsResponse(TypedDict, closed=True):
    items: NotRequired["capo_omics.types.run_group_list.RunGroupList"]
    """<p>A list of groups.</p>"""
    next_token: NotRequired["capo_omics.types.run_group_list_token.RunGroupListToken"]
    """<p>A pagination token that's included if more results are available.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRunGroupsResponse:
    out: ListRunGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_omics.types.run_group_list

        out["items"] = capo_omics.types.run_group_list._deserialize_json(data["items"])
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
