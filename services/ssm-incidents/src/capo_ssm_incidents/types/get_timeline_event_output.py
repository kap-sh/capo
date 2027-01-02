"""Generated from Smithy shape ``com.amazonaws.ssmincidents#GetTimelineEventOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_ssm_incidents.errors import DeserializationError

if TYPE_CHECKING:
    import capo_ssm_incidents.types.timeline_event


class GetTimelineEventOutput(TypedDict, closed=True):
    event: "capo_ssm_incidents.types.timeline_event.TimelineEvent"
    """<p>Details about the timeline event.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTimelineEventOutput:
    out: GetTimelineEventOutput = {}  # type: ignore[typeddict-item]
    if data.get("event") is not None:
        import capo_ssm_incidents.types.timeline_event

        out["event"] = capo_ssm_incidents.types.timeline_event._deserialize_json(
            data["event"]
        )
    else:
        raise DeserializationError("GetTimelineEventOutput.event required")
    return out
