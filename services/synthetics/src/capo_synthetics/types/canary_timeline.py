"""Generated from Smithy shape ``com.amazonaws.synthetics#CanaryTimeline``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_synthetics.types.timestamp


class CanaryTimeline(TypedDict, closed=True):
    created: NotRequired["capo_synthetics.types.timestamp.Timestamp"]
    """<p>The date and time the canary was created.</p>"""
    last_modified: NotRequired["capo_synthetics.types.timestamp.Timestamp"]
    """<p>The date and time the canary was most recently modified.</p>"""
    last_started: NotRequired["capo_synthetics.types.timestamp.Timestamp"]
    """<p>The date and time that the canary's most recent run started.</p>"""
    last_stopped: NotRequired["capo_synthetics.types.timestamp.Timestamp"]
    """<p>The date and time that the canary's most recent run ended.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CanaryTimeline:
    out: CanaryTimeline = {}  # type: ignore[typeddict-item]
    if data.get("Created") is not None:
        import capo_synthetics.types.timestamp

        out["created"] = capo_synthetics.types.timestamp._deserialize_json(
            data["Created"]
        )
    if data.get("LastModified") is not None:
        import capo_synthetics.types.timestamp

        out["last_modified"] = capo_synthetics.types.timestamp._deserialize_json(
            data["LastModified"]
        )
    if data.get("LastStarted") is not None:
        import capo_synthetics.types.timestamp

        out["last_started"] = capo_synthetics.types.timestamp._deserialize_json(
            data["LastStarted"]
        )
    if data.get("LastStopped") is not None:
        import capo_synthetics.types.timestamp

        out["last_stopped"] = capo_synthetics.types.timestamp._deserialize_json(
            data["LastStopped"]
        )
    return out
