"""Generated from Smithy shape ``com.amazonaws.codestarnotifications#ListEventTypesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codestar_notifications.types.event_type_batch
    import capo_codestar_notifications.types.next_token


class ListEventTypesResult(TypedDict, closed=True):
    event_types: NotRequired[
        "capo_codestar_notifications.types.event_type_batch.EventTypeBatch"
    ]
    """<p>Information about each event, including service name, resource type, event ID, and event name.</p>"""
    next_token: NotRequired["capo_codestar_notifications.types.next_token.NextToken"]
    """<p>An enumeration token that can be used in a request to return the next batch of the results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListEventTypesResult:
    out: ListEventTypesResult = {}  # type: ignore[typeddict-item]
    if data.get("EventTypes") is not None:
        import capo_codestar_notifications.types.event_type_batch

        out["event_types"] = (
            capo_codestar_notifications.types.event_type_batch._deserialize_json(
                data["EventTypes"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
