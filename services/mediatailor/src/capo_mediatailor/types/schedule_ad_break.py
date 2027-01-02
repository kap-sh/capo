"""Generated from Smithy shape ``com.amazonaws.mediatailor#ScheduleAdBreak``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__long
    import capo_mediatailor.types.__string
    import capo_mediatailor.types.__timestamp_unix


class ScheduleAdBreak(TypedDict, closed=True):
    approximate_duration_seconds: NotRequired["capo_mediatailor.types.__long.__long"]
    """<p>The approximate duration of the ad break, in seconds.</p>"""
    approximate_start_time: NotRequired[
        "capo_mediatailor.types.__timestamp_unix.__timestampUnix"
    ]
    """<p>The approximate time that the ad will start playing.</p>"""
    source_location_name: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>The name of the source location containing the VOD source used for the ad break.</p>"""
    vod_source_name: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>The name of the VOD source used for the ad break.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ScheduleAdBreak:
    out: ScheduleAdBreak = {}  # type: ignore[typeddict-item]
    if data.get("ApproximateDurationSeconds") is not None:
        out["approximate_duration_seconds"] = data["ApproximateDurationSeconds"]
    if data.get("ApproximateStartTime") is not None:
        import capo_mediatailor.types.__timestamp_unix

        out["approximate_start_time"] = (
            capo_mediatailor.types.__timestamp_unix._deserialize_json(
                data["ApproximateStartTime"]
            )
        )
    if data.get("SourceLocationName") is not None:
        out["source_location_name"] = data["SourceLocationName"]
    if data.get("VodSourceName") is not None:
        out["vod_source_name"] = data["VodSourceName"]
    return out
