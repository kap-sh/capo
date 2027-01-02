"""Generated from Smithy shape ``com.amazonaws.dataexchange#ListEventActionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.list_of_event_action_entry
    import capo_dataexchange.types.next_token


class ListEventActionsResponse(TypedDict, closed=True):
    event_actions: NotRequired[
        "capo_dataexchange.types.list_of_event_action_entry.ListOfEventActionEntry"
    ]
    """<p>The event action objects listed by the request.</p>"""
    next_token: NotRequired["capo_dataexchange.types.next_token.NextToken"]
    """<p>The token value retrieved from a previous call to access the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListEventActionsResponse:
    out: ListEventActionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("EventActions") is not None:
        import capo_dataexchange.types.list_of_event_action_entry

        out["event_actions"] = (
            capo_dataexchange.types.list_of_event_action_entry._deserialize_json(
                data["EventActions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
