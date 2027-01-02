"""Generated from Smithy shape ``com.amazonaws.opensearch#UpdateScheduledActionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.scheduled_action


class UpdateScheduledActionResponse(TypedDict, closed=True):
    scheduled_action: NotRequired[
        "capo_opensearch.types.scheduled_action.ScheduledAction"
    ]
    """<p>Information about the rescheduled action.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateScheduledActionResponse:
    out: UpdateScheduledActionResponse = {}  # type: ignore[typeddict-item]
    if data.get("ScheduledAction") is not None:
        import capo_opensearch.types.scheduled_action

        out["scheduled_action"] = (
            capo_opensearch.types.scheduled_action._deserialize_json(
                data["ScheduledAction"]
            )
        )
    return out
