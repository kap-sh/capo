"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#ClonedBlueGreenScheduledAction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.cloned_blue_green_scheduled_action_type
    import capo_elasticsearch_service.types.update_timestamp


class ClonedBlueGreenScheduledAction(TypedDict, closed=True):
    action: NotRequired[
        "capo_elasticsearch_service.types.cloned_blue_green_scheduled_action_type.ClonedBlueGreenScheduledActionType"
    ]
    """<p>The action that the service takes.</p>"""
    scheduled_time: NotRequired[
        "capo_elasticsearch_service.types.update_timestamp.UpdateTimestamp"
    ]
    """<p>The time at which the service takes the action.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ClonedBlueGreenScheduledAction:
    out: ClonedBlueGreenScheduledAction = {}  # type: ignore[typeddict-item]
    if data.get("Action") is not None:
        import capo_elasticsearch_service.types.cloned_blue_green_scheduled_action_type

        out["action"] = (
            capo_elasticsearch_service.types.cloned_blue_green_scheduled_action_type._deserialize_json(
                data["Action"]
            )
        )
    if data.get("ScheduledTime") is not None:
        import capo_elasticsearch_service.types.update_timestamp

        out["scheduled_time"] = (
            capo_elasticsearch_service.types.update_timestamp._deserialize_json(
                data["ScheduledTime"]
            )
        )
    return out
