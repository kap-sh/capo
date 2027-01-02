"""Generated from Smithy shape ``com.amazonaws.qbusiness#ListPluginActionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.actions
    import capo_qbusiness.types.next_token


class ListPluginActionsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_qbusiness.types.next_token.NextToken"]
    """<p>If the response is truncated, Amazon Q Business returns this token, which you can use in a later request to list the next set of plugin actions.</p>"""
    items: NotRequired["capo_qbusiness.types.actions.Actions"]
    """<p>An array of information on one or more plugin actions.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPluginActionsResponse:
    out: ListPluginActionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("items") is not None:
        import capo_qbusiness.types.actions

        out["items"] = capo_qbusiness.types.actions._deserialize_json(data["items"])
    return out
