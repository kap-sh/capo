"""Generated from Smithy shape ``com.amazonaws.mediatailor#DescribeProgramResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__list_of_ad_break
    import capo_mediatailor.types.__list_of_audience_media
    import capo_mediatailor.types.__map_of__string
    import capo_mediatailor.types.__string
    import capo_mediatailor.types.__timestamp_unix
    import capo_mediatailor.types.clip_range
    import capo_mediatailor.types.scte35_markers


class DescribeProgramResponse(TypedDict, closed=True):
    ad_breaks: NotRequired["capo_mediatailor.types.__list_of_ad_break.__listOfAdBreak"]
    """<p>The ad break configuration settings.</p>"""
    arn: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>The ARN of the program.</p>"""
    channel_name: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>The name of the channel that the program belongs to.</p>"""
    creation_time: NotRequired[
        "capo_mediatailor.types.__timestamp_unix.__timestampUnix"
    ]
    """<p>The timestamp of when the program was created.</p>"""
    live_source_name: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>The name of the LiveSource for this Program.</p>"""
    program_name: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>The name of the program.</p>"""
    scheduled_start_time: NotRequired[
        "capo_mediatailor.types.__timestamp_unix.__timestampUnix"
    ]
    """<p>The date and time that the program is scheduled to start in ISO 8601 format and Coordinated Universal Time (UTC). For example, the value 2021-03-27T17:48:16.751Z represents March 27, 2021 at 17:48:16.751 UTC.</p>"""
    source_location_name: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>The source location name.</p>"""
    vod_source_name: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>The name that's used to refer to a VOD source.</p>"""
    clip_range: NotRequired["capo_mediatailor.types.clip_range.ClipRange"]
    """<p>The clip range configuration settings.</p>"""
    duration_millis: NotRequired["int"]
    """<p>The duration of the live program in milliseconds.</p>"""
    audience_media: NotRequired[
        "capo_mediatailor.types.__list_of_audience_media.__listOfAudienceMedia"
    ]
    """<p>The list of AudienceMedia defined in program.</p>"""
    scte35_markers: NotRequired["capo_mediatailor.types.scte35_markers.Scte35Markers"]
    """<p>The SCTE-35 marker configuration for the program, if configured.</p>"""
    tags: NotRequired["capo_mediatailor.types.__map_of__string.__mapOf__string"]
    """<p>The tags assigned to the program. Tags are key-value pairs that you can associate with Amazon resources to help with organization, access control, and cost tracking. For more information, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/tagging.html">Tagging AWS Elemental MediaTailor Resources</a>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeProgramResponse:
    out: DescribeProgramResponse = {}  # type: ignore[typeddict-item]
    if data.get("AdBreaks") is not None:
        import capo_mediatailor.types.__list_of_ad_break

        out["ad_breaks"] = capo_mediatailor.types.__list_of_ad_break._deserialize_json(
            data["AdBreaks"]
        )
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("ChannelName") is not None:
        out["channel_name"] = data["ChannelName"]
    if data.get("CreationTime") is not None:
        import capo_mediatailor.types.__timestamp_unix

        out["creation_time"] = (
            capo_mediatailor.types.__timestamp_unix._deserialize_json(
                data["CreationTime"]
            )
        )
    if data.get("LiveSourceName") is not None:
        out["live_source_name"] = data["LiveSourceName"]
    if data.get("ProgramName") is not None:
        out["program_name"] = data["ProgramName"]
    if data.get("ScheduledStartTime") is not None:
        import capo_mediatailor.types.__timestamp_unix

        out["scheduled_start_time"] = (
            capo_mediatailor.types.__timestamp_unix._deserialize_json(
                data["ScheduledStartTime"]
            )
        )
    if data.get("SourceLocationName") is not None:
        out["source_location_name"] = data["SourceLocationName"]
    if data.get("VodSourceName") is not None:
        out["vod_source_name"] = data["VodSourceName"]
    if data.get("ClipRange") is not None:
        import capo_mediatailor.types.clip_range

        out["clip_range"] = capo_mediatailor.types.clip_range._deserialize_json(
            data["ClipRange"]
        )
    if data.get("DurationMillis") is not None:
        out["duration_millis"] = data["DurationMillis"]
    if data.get("AudienceMedia") is not None:
        import capo_mediatailor.types.__list_of_audience_media

        out["audience_media"] = (
            capo_mediatailor.types.__list_of_audience_media._deserialize_json(
                data["AudienceMedia"]
            )
        )
    if data.get("Scte35Markers") is not None:
        import capo_mediatailor.types.scte35_markers

        out["scte35_markers"] = capo_mediatailor.types.scte35_markers._deserialize_json(
            data["Scte35Markers"]
        )
    if data.get("tags") is not None:
        import capo_mediatailor.types.__map_of__string

        out["tags"] = capo_mediatailor.types.__map_of__string._deserialize_json(
            data["tags"]
        )
    return out
