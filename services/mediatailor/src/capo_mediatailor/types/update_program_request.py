"""Generated from Smithy shape ``com.amazonaws.mediatailor#UpdateProgramRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__list_of_ad_break
    import capo_mediatailor.types.__list_of_audience_media
    import capo_mediatailor.types.__string
    import capo_mediatailor.types.scte35_markers
    import capo_mediatailor.types.update_program_schedule_configuration


class UpdateProgramRequest(TypedDict, closed=True):
    ad_breaks: NotRequired["capo_mediatailor.types.__list_of_ad_break.__listOfAdBreak"]
    """<p>The ad break configuration settings.</p>"""
    channel_name: "capo_mediatailor.types.__string.__string"
    """<p>The name of the channel for this Program.</p>"""
    program_name: "capo_mediatailor.types.__string.__string"
    """<p>The name of the Program.</p>"""
    schedule_configuration: "capo_mediatailor.types.update_program_schedule_configuration.UpdateProgramScheduleConfiguration"
    """<p>The schedule configuration settings.</p>"""
    audience_media: NotRequired[
        "capo_mediatailor.types.__list_of_audience_media.__listOfAudienceMedia"
    ]
    """<p>The list of AudienceMedia defined in program.</p>"""
    scte35_markers: NotRequired["capo_mediatailor.types.scte35_markers.Scte35Markers"]
    """<p>The SCTE-35 marker configuration for the program. To emit program start and end boundary markers in the output manifests, specify <code>ProgramStartEndMarkers</code>. Omitting <code>Scte35Markers</code> removes any existing marker configuration from the program.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateProgramRequest) -> dict:
    out: dict = {}
    if "ad_breaks" in value:
        import capo_mediatailor.types.__list_of_ad_break

        out["AdBreaks"] = capo_mediatailor.types.__list_of_ad_break._serialize_json(
            value["ad_breaks"]
        )
    import capo_mediatailor.types.update_program_schedule_configuration

    out["ScheduleConfiguration"] = (
        capo_mediatailor.types.update_program_schedule_configuration._serialize_json(
            value["schedule_configuration"]
        )
    )
    if "audience_media" in value:
        import capo_mediatailor.types.__list_of_audience_media

        out["AudienceMedia"] = (
            capo_mediatailor.types.__list_of_audience_media._serialize_json(
                value["audience_media"]
            )
        )
    if "scte35_markers" in value:
        import capo_mediatailor.types.scte35_markers

        out["Scte35Markers"] = capo_mediatailor.types.scte35_markers._serialize_json(
            value["scte35_markers"]
        )
    return out
