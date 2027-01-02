"""Generated from Smithy shape ``com.amazonaws.iotevents#OnExitLifecycle``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events.types.events


class OnExitLifecycle(TypedDict, closed=True):
    events: NotRequired["capo_iot_events.types.events.Events"]
    """<p>Specifies the <code>actions</code> that are performed when the state is exited and the <code>condition</code> is <code>TRUE</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OnExitLifecycle) -> dict:
    out: dict = {}
    if "events" in value:
        import capo_iot_events.types.events

        out["events"] = capo_iot_events.types.events._serialize_json(value["events"])
    return out


def _deserialize_json(data: dict) -> OnExitLifecycle:
    out: OnExitLifecycle = {}  # type: ignore[typeddict-item]
    if data.get("events") is not None:
        import capo_iot_events.types.events

        out["events"] = capo_iot_events.types.events._deserialize_json(data["events"])
    return out
