"""Generated from Smithy shape ``com.amazonaws.mediaconnect#BlackFrames``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.state


class BlackFrames(TypedDict, closed=True):
    state: NotRequired["capo_mediaconnect.types.state.State"]
    """<p> Indicates whether the <code>BlackFrames</code> metric is enabled or disabled.</p>"""
    threshold_seconds: NotRequired["int"]
    """<p> Specifies the number of consecutive seconds of black frames that triggers an event or alert.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BlackFrames) -> dict:
    out: dict = {}
    if "state" in value:
        import capo_mediaconnect.types.state

        out["state"] = capo_mediaconnect.types.state._serialize_json(value["state"])
    if "threshold_seconds" in value:
        out["thresholdSeconds"] = value["threshold_seconds"]
    return out


def _deserialize_json(data: dict) -> BlackFrames:
    out: BlackFrames = {}  # type: ignore[typeddict-item]
    if data.get("state") is not None:
        import capo_mediaconnect.types.state

        out["state"] = capo_mediaconnect.types.state._deserialize_json(data["state"])
    if data.get("thresholdSeconds") is not None:
        out["threshold_seconds"] = data["thresholdSeconds"]
    return out
