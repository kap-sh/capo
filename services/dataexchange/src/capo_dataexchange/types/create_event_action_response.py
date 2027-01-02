"""Generated from Smithy shape ``com.amazonaws.dataexchange#CreateEventActionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.action
    import capo_dataexchange.types.arn
    import capo_dataexchange.types.event
    import capo_dataexchange.types.id
    import capo_dataexchange.types.map_of__string
    import capo_dataexchange.types.timestamp


class CreateEventActionResponse(TypedDict, closed=True):
    action: NotRequired["capo_dataexchange.types.action.Action"]
    """<p>What occurs after a certain event.</p>"""
    arn: NotRequired["capo_dataexchange.types.arn.Arn"]
    """<p>The ARN for the event action.</p>"""
    created_at: NotRequired["capo_dataexchange.types.timestamp.Timestamp"]
    """<p>The date and time that the event action was created, in ISO 8601 format.</p>"""
    event: NotRequired["capo_dataexchange.types.event.Event"]
    """<p>What occurs to start an action.</p>"""
    id: NotRequired["capo_dataexchange.types.id.Id"]
    """<p>The unique identifier for the event action.</p>"""
    tags: NotRequired["capo_dataexchange.types.map_of__string.MapOf__string"]
    """<p>The tags for the event action.</p>"""
    updated_at: NotRequired["capo_dataexchange.types.timestamp.Timestamp"]
    """<p>The date and time that the event action was last updated, in ISO 8601 format.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateEventActionResponse:
    out: CreateEventActionResponse = {}  # type: ignore[typeddict-item]
    if data.get("Action") is not None:
        import capo_dataexchange.types.action

        out["action"] = capo_dataexchange.types.action._deserialize_json(data["Action"])
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("CreatedAt") is not None:
        import capo_dataexchange.types.timestamp

        out["created_at"] = capo_dataexchange.types.timestamp._deserialize_json(
            data["CreatedAt"]
        )
    if data.get("Event") is not None:
        import capo_dataexchange.types.event

        out["event"] = capo_dataexchange.types.event._deserialize_json(data["Event"])
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Tags") is not None:
        import capo_dataexchange.types.map_of__string

        out["tags"] = capo_dataexchange.types.map_of__string._deserialize_json(
            data["Tags"]
        )
    if data.get("UpdatedAt") is not None:
        import capo_dataexchange.types.timestamp

        out["updated_at"] = capo_dataexchange.types.timestamp._deserialize_json(
            data["UpdatedAt"]
        )
    return out
