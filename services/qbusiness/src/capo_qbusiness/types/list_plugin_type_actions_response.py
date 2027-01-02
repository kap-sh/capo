"""Generated from Smithy shape ``com.amazonaws.qbusiness#ListPluginTypeActionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.actions
    import capo_qbusiness.types.next_token


class ListPluginTypeActionsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_qbusiness.types.next_token.NextToken"]
    """<p>If the response is truncated, Amazon Q Business returns this token, which you can use in a later request to list the next set of plugins.</p>"""
    items: NotRequired["capo_qbusiness.types.actions.Actions"]
    """<p>An array of information on one or more plugins.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPluginTypeActionsResponse:
    out: ListPluginTypeActionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("items") is not None:
        import capo_qbusiness.types.actions

        out["items"] = capo_qbusiness.types.actions._deserialize_json(data["items"])
    return out
