"""Generated from Smithy shape ``com.amazonaws.mediatailor#AlternateMedia``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__list_of_ad_break
    import capo_mediatailor.types.__long
    import capo_mediatailor.types.__string
    import capo_mediatailor.types.clip_range
    import capo_mediatailor.types.scte35_markers


class AlternateMedia(TypedDict, closed=True):
    source_location_name: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>The name of the source location for alternateMedia.</p>"""
    live_source_name: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>The name of the live source for alternateMedia.</p>"""
    vod_source_name: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>The name of the VOD source for alternateMedia.</p>"""
    clip_range: NotRequired["capo_mediatailor.types.clip_range.ClipRange"]
    scheduled_start_time_millis: NotRequired["capo_mediatailor.types.__long.__long"]
    """<p>The date and time that the alternateMedia is scheduled to start, in epoch milliseconds.</p>"""
    ad_breaks: NotRequired["capo_mediatailor.types.__list_of_ad_break.__listOfAdBreak"]
    """<p>Ad break configuration parameters defined in AlternateMedia.</p>"""
    duration_millis: NotRequired["capo_mediatailor.types.__long.__long"]
    """<p>The duration of the alternateMedia in milliseconds.</p>"""
    scte35_markers: NotRequired["capo_mediatailor.types.scte35_markers.Scte35Markers"]
    """<p>The SCTE-35 marker configuration for this alternate media item. Configured independently of the parent program's markers.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AlternateMedia) -> dict:
    out: dict = {}
    if "source_location_name" in value:
        out["SourceLocationName"] = value["source_location_name"]
    if "live_source_name" in value:
        out["LiveSourceName"] = value["live_source_name"]
    if "vod_source_name" in value:
        out["VodSourceName"] = value["vod_source_name"]
    if "clip_range" in value:
        import capo_mediatailor.types.clip_range

        out["ClipRange"] = capo_mediatailor.types.clip_range._serialize_json(
            value["clip_range"]
        )
    if "scheduled_start_time_millis" in value:
        out["ScheduledStartTimeMillis"] = value["scheduled_start_time_millis"]
    if "ad_breaks" in value:
        import capo_mediatailor.types.__list_of_ad_break

        out["AdBreaks"] = capo_mediatailor.types.__list_of_ad_break._serialize_json(
            value["ad_breaks"]
        )
    if "duration_millis" in value:
        out["DurationMillis"] = value["duration_millis"]
    if "scte35_markers" in value:
        import capo_mediatailor.types.scte35_markers

        out["Scte35Markers"] = capo_mediatailor.types.scte35_markers._serialize_json(
            value["scte35_markers"]
        )
    return out


def _deserialize_json(data: dict) -> AlternateMedia:
    out: AlternateMedia = {}  # type: ignore[typeddict-item]
    if data.get("SourceLocationName") is not None:
        out["source_location_name"] = data["SourceLocationName"]
    if data.get("LiveSourceName") is not None:
        out["live_source_name"] = data["LiveSourceName"]
    if data.get("VodSourceName") is not None:
        out["vod_source_name"] = data["VodSourceName"]
    if data.get("ClipRange") is not None:
        import capo_mediatailor.types.clip_range

        out["clip_range"] = capo_mediatailor.types.clip_range._deserialize_json(
            data["ClipRange"]
        )
    if data.get("ScheduledStartTimeMillis") is not None:
        out["scheduled_start_time_millis"] = data["ScheduledStartTimeMillis"]
    if data.get("AdBreaks") is not None:
        import capo_mediatailor.types.__list_of_ad_break

        out["ad_breaks"] = capo_mediatailor.types.__list_of_ad_break._deserialize_json(
            data["AdBreaks"]
        )
    if data.get("DurationMillis") is not None:
        out["duration_millis"] = data["DurationMillis"]
    if data.get("Scte35Markers") is not None:
        import capo_mediatailor.types.scte35_markers

        out["scte35_markers"] = capo_mediatailor.types.scte35_markers._deserialize_json(
            data["Scte35Markers"]
        )
    return out
