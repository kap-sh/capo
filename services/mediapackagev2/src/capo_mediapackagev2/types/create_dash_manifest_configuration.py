"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#CreateDashManifestConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackagev2.types.dash_audio_timeline_pattern
    import capo_mediapackagev2.types.dash_availability_start_time_configuration
    import capo_mediapackagev2.types.dash_bandwidth_reporting_mode
    import capo_mediapackagev2.types.dash_base_urls
    import capo_mediapackagev2.types.dash_compactness
    import capo_mediapackagev2.types.dash_drm_signaling
    import capo_mediapackagev2.types.dash_dvb_settings
    import capo_mediapackagev2.types.dash_period_triggers
    import capo_mediapackagev2.types.dash_profiles
    import capo_mediapackagev2.types.dash_program_information
    import capo_mediapackagev2.types.dash_segment_template_format
    import capo_mediapackagev2.types.dash_subtitle_configuration
    import capo_mediapackagev2.types.dash_utc_timing
    import capo_mediapackagev2.types.filter_configuration
    import capo_mediapackagev2.types.manifest_name
    import capo_mediapackagev2.types.scte_dash
    import capo_mediapackagev2.types.uri_path_type


class CreateDashManifestConfiguration(TypedDict, closed=True):
    manifest_name: "capo_mediapackagev2.types.manifest_name.ManifestName"
    """<p>A short string that's appended to the endpoint URL. The child manifest name creates a unique path to this endpoint.</p>"""
    manifest_window_seconds: NotRequired["int"]
    """<p>The total duration (in seconds) of the manifest's content.</p>"""
    filter_configuration: NotRequired[
        "capo_mediapackagev2.types.filter_configuration.FilterConfiguration"
    ]
    min_update_period_seconds: NotRequired["int"]
    """<p>Minimum amount of time (in seconds) that the player should wait before requesting updates to the manifest.</p>"""
    min_buffer_time_seconds: NotRequired["int"]
    """<p>Minimum amount of content (in seconds) that a player must keep available in the buffer.</p>"""
    suggested_presentation_delay_seconds: NotRequired["int"]
    """<p>The amount of time (in seconds) that the player should be from the end of the manifest.</p>"""
    segment_template_format: NotRequired[
        "capo_mediapackagev2.types.dash_segment_template_format.DashSegmentTemplateFormat"
    ]
    """<p>Determines the type of variable used in the <code>media</code> URL of the <code>SegmentTemplate</code> tag in the manifest. Also specifies if segment timeline information is included in <code>SegmentTimeline</code> or <code>SegmentTemplate</code>.</p> <p>Value description:</p> <ul> <li> <p> <code>NUMBER_WITH_TIMELINE</code> - The <code>$Number$</code> variable is used in the <code>media</code> URL. The value of this variable is the sequential number of the segment. A full <code>SegmentTimeline</code> object is presented in each <code>SegmentTemplate</code>.</p> </li> </ul>"""
    period_triggers: NotRequired[
        "capo_mediapackagev2.types.dash_period_triggers.DashPeriodTriggers"
    ]
    """<p>A list of triggers that controls when AWS Elemental MediaPackage separates the MPEG-DASH manifest into multiple periods. Type <code>ADS</code> to indicate that AWS Elemental MediaPackage must create periods in the output manifest that correspond to SCTE-35 ad markers in the input source. Leave this value empty to indicate that the manifest is contained all in one period. For more information about periods in the DASH manifest, see <a href="https://docs.aws.amazon.com/mediapackage/latest/userguide/multi-period.html">Multi-period DASH in AWS Elemental MediaPackage</a>.</p>"""
    scte_dash: NotRequired["capo_mediapackagev2.types.scte_dash.ScteDash"]
    """<p>The SCTE configuration.</p>"""
    drm_signaling: NotRequired[
        "capo_mediapackagev2.types.dash_drm_signaling.DashDrmSignaling"
    ]
    """<p>Determines how the DASH manifest signals the DRM content.</p>"""
    utc_timing: NotRequired["capo_mediapackagev2.types.dash_utc_timing.DashUtcTiming"]
    """<p>Determines the type of UTC timing included in the DASH Media Presentation Description (MPD).</p>"""
    profiles: NotRequired["capo_mediapackagev2.types.dash_profiles.DashProfiles"]
    """<p>The profile that the output is compliant with.</p>"""
    base_urls: NotRequired["capo_mediapackagev2.types.dash_base_urls.DashBaseUrls"]
    """<p>The base URLs to use for retrieving segments.</p>"""
    program_information: NotRequired[
        "capo_mediapackagev2.types.dash_program_information.DashProgramInformation"
    ]
    """<p>Details about the content that you want MediaPackage to pass through in the manifest to the playback device.</p>"""
    dvb_settings: NotRequired[
        "capo_mediapackagev2.types.dash_dvb_settings.DashDvbSettings"
    ]
    """<p>For endpoints that use the DVB-DASH profile only. The font download and error reporting information that you want MediaPackage to pass through to the manifest.</p>"""
    compactness: NotRequired[
        "capo_mediapackagev2.types.dash_compactness.DashCompactness"
    ]
    """<p>The layout of the DASH manifest that MediaPackage produces. <code>STANDARD</code> indicates a default manifest, which is compacted. <code>NONE</code> indicates a full manifest.</p> <p>For information about compactness, see <a href="https://docs.aws.amazon.com/mediapackage/latest/userguide/compacted.html">DASH manifest compactness</a> in the <i>Elemental MediaPackage v2 User Guide</i>.</p>"""
    bandwidth_reporting_mode: NotRequired[
        "capo_mediapackagev2.types.dash_bandwidth_reporting_mode.DashBandwidthReportingMode"
    ]
    """<p>Specifies how MediaPackage calculates the <code>bandwidth</code> attribute of regular (non-iFrame) video <code>Representation</code> elements in the DASH manifest. Audio, subtitle, image, and iFrame-only (trick-play) representations are unchanged.</p> <p>The allowed values are:</p> <ul> <li> <p> <code>AVERAGE</code> – MediaPackage reports the average bitrate of the source video track. This is the default.</p> </li> <li> <p> <code>MAX</code> – MediaPackage reports the peak bitrate of the video stream.</p> </li> </ul> <p>For information about bandwidth reporting, see <a href="https://docs.aws.amazon.com/mediapackage/latest/userguide/dash-bandwidth-reporting.html">DASH bandwidth reporting</a> in the <i>Elemental MediaPackage v2 User Guide</i>.</p>"""
    audio_timeline_pattern: NotRequired[
        "capo_mediapackagev2.types.dash_audio_timeline_pattern.DashAudioTimelinePattern"
    ]
    """<p>How MediaPackage represents the audio timeline in the DASH manifest. This setting applies DASH Segment Duration Patternization, as defined in the MPEG-DASH specification, to audio adaptation sets. When set to <code>PATTERNED</code>, MediaPackage uses a pattern-based segment template for audio, which reduces manifest size by expressing repeating segment durations as a pattern instead of listing each segment individually. When set to <code>NONE</code>, the manifest contains an explicit timeline that lists each audio segment.</p> <p>Valid values: <code>NONE</code> | <code>PATTERNED</code> </p> <p>For information about audio timeline patterns, see <a href="https://docs.aws.amazon.com/mediapackage/latest/userguide/dash-audio-timeline-pattern.html">DASH audio timeline pattern</a> in the <i>Elemental MediaPackage v2 User Guide</i>.</p>"""
    subtitle_configuration: NotRequired[
        "capo_mediapackagev2.types.dash_subtitle_configuration.DashSubtitleConfiguration"
    ]
    """<p>The configuration for DASH subtitles.</p>"""
    uri_path_type: NotRequired["capo_mediapackagev2.types.uri_path_type.UriPathType"]
    """<p>The type of path to use in manifest URIs. <code>LEAF</code> uses leaf-relative paths (for example, <code>index_1.mpd</code>). <code>ROOT</code> uses root-relative paths that include the full path from root (for example, <code>/out/v1/channel-group/channel/endpoint/index_1.mpd</code>). If you don't specify a value, the default is <code>LEAF</code>.</p>"""
    availability_start_time_configuration: NotRequired[
        "capo_mediapackagev2.types.dash_availability_start_time_configuration.DashAvailabilityStartTimeConfiguration"
    ]
    """<p>The configuration for the DASH <code>availabilityStartTime</code> attribute of the Media Presentation Description (MPD). If you don't specify a value, MediaPackage uses the default availability start time of <code>2024-01-01T00:00:00Z</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateDashManifestConfiguration) -> dict:
    out: dict = {}
    out["ManifestName"] = value["manifest_name"]
    if "manifest_window_seconds" in value:
        out["ManifestWindowSeconds"] = value["manifest_window_seconds"]
    if "filter_configuration" in value:
        import capo_mediapackagev2.types.filter_configuration

        out["FilterConfiguration"] = (
            capo_mediapackagev2.types.filter_configuration._serialize_json(
                value["filter_configuration"]
            )
        )
    if "min_update_period_seconds" in value:
        out["MinUpdatePeriodSeconds"] = value["min_update_period_seconds"]
    if "min_buffer_time_seconds" in value:
        out["MinBufferTimeSeconds"] = value["min_buffer_time_seconds"]
    if "suggested_presentation_delay_seconds" in value:
        out["SuggestedPresentationDelaySeconds"] = value[
            "suggested_presentation_delay_seconds"
        ]
    if "segment_template_format" in value:
        import capo_mediapackagev2.types.dash_segment_template_format

        out["SegmentTemplateFormat"] = (
            capo_mediapackagev2.types.dash_segment_template_format._serialize_json(
                value["segment_template_format"]
            )
        )
    if "period_triggers" in value:
        import capo_mediapackagev2.types.dash_period_triggers

        out["PeriodTriggers"] = (
            capo_mediapackagev2.types.dash_period_triggers._serialize_json(
                value["period_triggers"]
            )
        )
    if "scte_dash" in value:
        import capo_mediapackagev2.types.scte_dash

        out["ScteDash"] = capo_mediapackagev2.types.scte_dash._serialize_json(
            value["scte_dash"]
        )
    if "drm_signaling" in value:
        import capo_mediapackagev2.types.dash_drm_signaling

        out["DrmSignaling"] = (
            capo_mediapackagev2.types.dash_drm_signaling._serialize_json(
                value["drm_signaling"]
            )
        )
    if "utc_timing" in value:
        import capo_mediapackagev2.types.dash_utc_timing

        out["UtcTiming"] = capo_mediapackagev2.types.dash_utc_timing._serialize_json(
            value["utc_timing"]
        )
    if "profiles" in value:
        import capo_mediapackagev2.types.dash_profiles

        out["Profiles"] = capo_mediapackagev2.types.dash_profiles._serialize_json(
            value["profiles"]
        )
    if "base_urls" in value:
        import capo_mediapackagev2.types.dash_base_urls

        out["BaseUrls"] = capo_mediapackagev2.types.dash_base_urls._serialize_json(
            value["base_urls"]
        )
    if "program_information" in value:
        import capo_mediapackagev2.types.dash_program_information

        out["ProgramInformation"] = (
            capo_mediapackagev2.types.dash_program_information._serialize_json(
                value["program_information"]
            )
        )
    if "dvb_settings" in value:
        import capo_mediapackagev2.types.dash_dvb_settings

        out["DvbSettings"] = (
            capo_mediapackagev2.types.dash_dvb_settings._serialize_json(
                value["dvb_settings"]
            )
        )
    if "compactness" in value:
        import capo_mediapackagev2.types.dash_compactness

        out["Compactness"] = capo_mediapackagev2.types.dash_compactness._serialize_json(
            value["compactness"]
        )
    if "bandwidth_reporting_mode" in value:
        import capo_mediapackagev2.types.dash_bandwidth_reporting_mode

        out["BandwidthReportingMode"] = (
            capo_mediapackagev2.types.dash_bandwidth_reporting_mode._serialize_json(
                value["bandwidth_reporting_mode"]
            )
        )
    if "audio_timeline_pattern" in value:
        import capo_mediapackagev2.types.dash_audio_timeline_pattern

        out["AudioTimelinePattern"] = (
            capo_mediapackagev2.types.dash_audio_timeline_pattern._serialize_json(
                value["audio_timeline_pattern"]
            )
        )
    if "subtitle_configuration" in value:
        import capo_mediapackagev2.types.dash_subtitle_configuration

        out["SubtitleConfiguration"] = (
            capo_mediapackagev2.types.dash_subtitle_configuration._serialize_json(
                value["subtitle_configuration"]
            )
        )
    if "uri_path_type" in value:
        import capo_mediapackagev2.types.uri_path_type

        out["UriPathType"] = capo_mediapackagev2.types.uri_path_type._serialize_json(
            value["uri_path_type"]
        )
    if "availability_start_time_configuration" in value:
        import capo_mediapackagev2.types.dash_availability_start_time_configuration

        out["AvailabilityStartTimeConfiguration"] = (
            capo_mediapackagev2.types.dash_availability_start_time_configuration._serialize_json(
                value["availability_start_time_configuration"]
            )
        )
    return out
