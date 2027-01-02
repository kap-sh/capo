"""Generated from Smithy shape ``com.amazonaws.customerprofiles#EventTriggerSummaryItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.name
    import capo_customer_profiles.types.tag_map
    import capo_customer_profiles.types.text
    import capo_customer_profiles.types.timestamp
    import capo_customer_profiles.types.type_name


class EventTriggerSummaryItem(TypedDict, closed=True):
    object_type_name: NotRequired["capo_customer_profiles.types.type_name.typeName"]
    """<p>The unique name of the object type.</p>"""
    event_trigger_name: NotRequired["capo_customer_profiles.types.name.name"]
    """<p>The unique name of the event trigger.</p>"""
    description: NotRequired["capo_customer_profiles.types.text.text"]
    """<p>The description of the event trigger.</p>"""
    created_at: NotRequired["capo_customer_profiles.types.timestamp.timestamp"]
    """<p>The timestamp of when the event trigger was created.</p>"""
    last_updated_at: NotRequired["capo_customer_profiles.types.timestamp.timestamp"]
    """<p>The timestamp of when the event trigger was most recently updated.</p>"""
    tags: NotRequired["capo_customer_profiles.types.tag_map.TagMap"]
    """<p>An array of key-value pairs to apply to this resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EventTriggerSummaryItem:
    out: EventTriggerSummaryItem = {}  # type: ignore[typeddict-item]
    if data.get("ObjectTypeName") is not None:
        out["object_type_name"] = data["ObjectTypeName"]
    if data.get("EventTriggerName") is not None:
        out["event_trigger_name"] = data["EventTriggerName"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("CreatedAt") is not None:
        import capo_customer_profiles.types.timestamp

        out["created_at"] = capo_customer_profiles.types.timestamp._deserialize_json(
            data["CreatedAt"]
        )
    if data.get("LastUpdatedAt") is not None:
        import capo_customer_profiles.types.timestamp

        out["last_updated_at"] = (
            capo_customer_profiles.types.timestamp._deserialize_json(
                data["LastUpdatedAt"]
            )
        )
    if data.get("Tags") is not None:
        import capo_customer_profiles.types.tag_map

        out["tags"] = capo_customer_profiles.types.tag_map._deserialize_json(
            data["Tags"]
        )
    return out
