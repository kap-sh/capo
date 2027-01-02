"""Generated from Smithy shape ``com.amazonaws.mediatailor#ScheduleEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__list_of_schedule_ad_break
    import capo_mediatailor.types.__long
    import capo_mediatailor.types.__string
    import capo_mediatailor.types.__timestamp_unix
    import capo_mediatailor.types.audiences
    import capo_mediatailor.types.schedule_entry_type
    import capo_mediatailor.types.scte35_markers


class ScheduleEntry(TypedDict, closed=True):
    approximate_duration_seconds: NotRequired["capo_mediatailor.types.__long.__long"]
    """<p>The approximate duration of this program, in seconds.</p>"""
    approximate_start_time: NotRequired[
        "capo_mediatailor.types.__timestamp_unix.__timestampUnix"
    ]
    """<p>The approximate time that the program will start playing.</p>"""
    arn: "capo_mediatailor.types.__string.__string"
    """<p>The ARN of the program.</p>"""
    channel_name: "capo_mediatailor.types.__string.__string"
    """<p>The name of the channel that uses this schedule.</p>"""
    live_source_name: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>The name of the live source used for the program.</p>"""
    program_name: "capo_mediatailor.types.__string.__string"
    """<p>The name of the program.</p>"""
    schedule_ad_breaks: NotRequired[
        "capo_mediatailor.types.__list_of_schedule_ad_break.__listOfScheduleAdBreak"
    ]
    """<p>The schedule's ad break properties.</p>"""
    schedule_entry_type: NotRequired[
        "capo_mediatailor.types.schedule_entry_type.ScheduleEntryType"
    ]
    """<p>The type of schedule entry.</p>"""
    source_location_name: "capo_mediatailor.types.__string.__string"
    """<p>The name of the source location.</p>"""
    vod_source_name: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>The name of the VOD source.</p>"""
    audiences: NotRequired["capo_mediatailor.types.audiences.Audiences"]
    """<p>The list of audiences defined in ScheduleEntry.</p>"""
    scte35_markers: NotRequired["capo_mediatailor.types.scte35_markers.Scte35Markers"]
    """<p>The SCTE-35 marker configuration for the program in this schedule entry, if configured.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ScheduleEntry:
    out: ScheduleEntry = {}  # type: ignore[typeddict-item]
    if data.get("ApproximateDurationSeconds") is not None:
        out["approximate_duration_seconds"] = data["ApproximateDurationSeconds"]
    if data.get("ApproximateStartTime") is not None:
        import capo_mediatailor.types.__timestamp_unix

        out["approximate_start_time"] = (
            capo_mediatailor.types.__timestamp_unix._deserialize_json(
                data["ApproximateStartTime"]
            )
        )
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    if data.get("ChannelName") is not None:
        out["channel_name"] = data["ChannelName"]
    else:
        out["channel_name"] = ""
    if data.get("LiveSourceName") is not None:
        out["live_source_name"] = data["LiveSourceName"]
    if data.get("ProgramName") is not None:
        out["program_name"] = data["ProgramName"]
    else:
        out["program_name"] = ""
    if data.get("ScheduleAdBreaks") is not None:
        import capo_mediatailor.types.__list_of_schedule_ad_break

        out["schedule_ad_breaks"] = (
            capo_mediatailor.types.__list_of_schedule_ad_break._deserialize_json(
                data["ScheduleAdBreaks"]
            )
        )
    if data.get("ScheduleEntryType") is not None:
        import capo_mediatailor.types.schedule_entry_type

        out["schedule_entry_type"] = (
            capo_mediatailor.types.schedule_entry_type._deserialize_json(
                data["ScheduleEntryType"]
            )
        )
    if data.get("SourceLocationName") is not None:
        out["source_location_name"] = data["SourceLocationName"]
    else:
        out["source_location_name"] = ""
    if data.get("VodSourceName") is not None:
        out["vod_source_name"] = data["VodSourceName"]
    if data.get("Audiences") is not None:
        import capo_mediatailor.types.audiences

        out["audiences"] = capo_mediatailor.types.audiences._deserialize_json(
            data["Audiences"]
        )
    if data.get("Scte35Markers") is not None:
        import capo_mediatailor.types.scte35_markers

        out["scte35_markers"] = capo_mediatailor.types.scte35_markers._deserialize_json(
            data["Scte35Markers"]
        )
    return out
