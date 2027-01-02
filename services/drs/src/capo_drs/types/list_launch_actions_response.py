"""Generated from Smithy shape ``com.amazonaws.drs#ListLaunchActionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.launch_actions
    import capo_drs.types.pagination_token


class ListLaunchActionsResponse(TypedDict, closed=True):
    items: NotRequired["capo_drs.types.launch_actions.LaunchActions"]
    """<p>List of resource launch actions.</p>"""
    next_token: NotRequired["capo_drs.types.pagination_token.PaginationToken"]
    """<p>Next token returned when listing resource launch actions.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListLaunchActionsResponse:
    out: ListLaunchActionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_drs.types.launch_actions

        out["items"] = capo_drs.types.launch_actions._deserialize_json(data["items"])
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
