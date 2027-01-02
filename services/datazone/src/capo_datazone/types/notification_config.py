"""Generated from Smithy shape ``com.amazonaws.datazone#NotificationConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.notify_on_states


class NotificationConfig(TypedDict, closed=True):
    notify_on: "capo_datazone.types.notify_on_states.NotifyOnStates"
    """<p>The notebook run states that trigger notifications. You can specify up to 7 states, and the ordering of the states is not significant.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: NotificationConfig) -> dict:
    out: dict = {}
    import capo_datazone.types.notify_on_states

    out["notifyOn"] = capo_datazone.types.notify_on_states._serialize_json(
        value["notify_on"]
    )
    return out


def _deserialize_json(data: dict) -> NotificationConfig:
    out: NotificationConfig = {}  # type: ignore[typeddict-item]
    if data.get("notifyOn") is not None:
        import capo_datazone.types.notify_on_states

        out["notify_on"] = capo_datazone.types.notify_on_states._deserialize_json(
            data["notifyOn"]
        )
    else:
        out["notify_on"] = []
    return out
