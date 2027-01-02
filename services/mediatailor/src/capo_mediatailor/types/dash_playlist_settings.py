"""Generated from Smithy shape ``com.amazonaws.mediatailor#DashPlaylistSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__integer


class DashPlaylistSettings(TypedDict, closed=True):
    manifest_window_seconds: NotRequired["capo_mediatailor.types.__integer.__integer"]
    """<p>The total duration (in seconds) of each manifest. Minimum value: <code>30</code> seconds. Maximum value: <code>3600</code> seconds.</p>"""
    min_buffer_time_seconds: NotRequired["capo_mediatailor.types.__integer.__integer"]
    """<p>Minimum amount of content (measured in seconds) that a player must keep available in the buffer. Minimum value: <code>2</code> seconds. Maximum value: <code>60</code> seconds.</p>"""
    min_update_period_seconds: NotRequired["capo_mediatailor.types.__integer.__integer"]
    """<p>Minimum amount of time (in seconds) that the player should wait before requesting updates to the manifest. Minimum value: <code>2</code> seconds. Maximum value: <code>60</code> seconds.</p>"""
    suggested_presentation_delay_seconds: NotRequired[
        "capo_mediatailor.types.__integer.__integer"
    ]
    """<p>Amount of time (in seconds) that the player should be from the live point at the end of the manifest. Minimum value: <code>2</code> seconds. Maximum value: <code>60</code> seconds.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DashPlaylistSettings) -> dict:
    out: dict = {}
    if "manifest_window_seconds" in value:
        out["ManifestWindowSeconds"] = value["manifest_window_seconds"]
    if "min_buffer_time_seconds" in value:
        out["MinBufferTimeSeconds"] = value["min_buffer_time_seconds"]
    if "min_update_period_seconds" in value:
        out["MinUpdatePeriodSeconds"] = value["min_update_period_seconds"]
    if "suggested_presentation_delay_seconds" in value:
        out["SuggestedPresentationDelaySeconds"] = value[
            "suggested_presentation_delay_seconds"
        ]
    return out


def _deserialize_json(data: dict) -> DashPlaylistSettings:
    out: DashPlaylistSettings = {}  # type: ignore[typeddict-item]
    if data.get("ManifestWindowSeconds") is not None:
        out["manifest_window_seconds"] = data["ManifestWindowSeconds"]
    if data.get("MinBufferTimeSeconds") is not None:
        out["min_buffer_time_seconds"] = data["MinBufferTimeSeconds"]
    if data.get("MinUpdatePeriodSeconds") is not None:
        out["min_update_period_seconds"] = data["MinUpdatePeriodSeconds"]
    if data.get("SuggestedPresentationDelaySeconds") is not None:
        out["suggested_presentation_delay_seconds"] = data[
            "SuggestedPresentationDelaySeconds"
        ]
    return out
