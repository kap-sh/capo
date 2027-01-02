"""Generated from Smithy shape ``com.amazonaws.iotsitewise#MetricWindow``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.tumbling_window


class MetricWindow(TypedDict, closed=True):
    tumbling: NotRequired["capo_iotsitewise.types.tumbling_window.TumblingWindow"]
    """<p>The tumbling time interval window.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MetricWindow) -> dict:
    out: dict = {}
    if "tumbling" in value:
        import capo_iotsitewise.types.tumbling_window

        out["tumbling"] = capo_iotsitewise.types.tumbling_window._serialize_json(
            value["tumbling"]
        )
    return out


def _deserialize_json(data: dict) -> MetricWindow:
    out: MetricWindow = {}  # type: ignore[typeddict-item]
    if data.get("tumbling") is not None:
        import capo_iotsitewise.types.tumbling_window

        out["tumbling"] = capo_iotsitewise.types.tumbling_window._deserialize_json(
            data["tumbling"]
        )
    return out
