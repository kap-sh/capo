"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#DashUtcTiming``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackagev2.types.dash_utc_timing_mode


class DashUtcTiming(TypedDict, closed=True):
    timing_mode: NotRequired[
        "capo_mediapackagev2.types.dash_utc_timing_mode.DashUtcTimingMode"
    ]
    """<p>The UTC timing mode.</p>"""
    timing_source: NotRequired["str"]
    """<p>The the method that the player uses to synchronize to coordinated universal time (UTC) wall clock time.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DashUtcTiming) -> dict:
    out: dict = {}
    if "timing_mode" in value:
        import capo_mediapackagev2.types.dash_utc_timing_mode

        out["TimingMode"] = (
            capo_mediapackagev2.types.dash_utc_timing_mode._serialize_json(
                value["timing_mode"]
            )
        )
    if "timing_source" in value:
        out["TimingSource"] = value["timing_source"]
    return out


def _deserialize_json(data: dict) -> DashUtcTiming:
    out: DashUtcTiming = {}  # type: ignore[typeddict-item]
    if data.get("TimingMode") is not None:
        import capo_mediapackagev2.types.dash_utc_timing_mode

        out["timing_mode"] = (
            capo_mediapackagev2.types.dash_utc_timing_mode._deserialize_json(
                data["TimingMode"]
            )
        )
    if data.get("TimingSource") is not None:
        out["timing_source"] = data["TimingSource"]
    return out
