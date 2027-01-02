"""Generated from Smithy shape ``com.amazonaws.mediaconvert#HlsGroupSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__double_min0_max2147483647
    import capo_mediaconvert.types.__integer_min0_max3600
    import capo_mediaconvert.types.__integer_min0_max2147483647
    import capo_mediaconvert.types.__integer_min1_max2147483647
    import capo_mediaconvert.types.__integer_min_negative2147483648_max2147483647
    import capo_mediaconvert.types.__list_of_hls_ad_markers
    import capo_mediaconvert.types.__list_of_hls_additional_manifest
    import capo_mediaconvert.types.__list_of_hls_caption_language_mapping
    import capo_mediaconvert.types.__list_of_hls_image_based_trick_play_variant
    import capo_mediaconvert.types.__string
    import capo_mediaconvert.types.__string_pattern_s3
    import capo_mediaconvert.types.destination_settings
    import capo_mediaconvert.types.hls_audio_only_header
    import capo_mediaconvert.types.hls_caption_language_setting
    import capo_mediaconvert.types.hls_caption_segment_length_control
    import capo_mediaconvert.types.hls_client_cache
    import capo_mediaconvert.types.hls_codec_specification
    import capo_mediaconvert.types.hls_directory_structure
    import capo_mediaconvert.types.hls_encryption_settings
    import capo_mediaconvert.types.hls_final_segment_fill
    import capo_mediaconvert.types.hls_image_based_trick_play
    import capo_mediaconvert.types.hls_image_based_trick_play_settings
    import capo_mediaconvert.types.hls_manifest_compression
    import capo_mediaconvert.types.hls_manifest_duration_format
    import capo_mediaconvert.types.hls_output_selection
    import capo_mediaconvert.types.hls_program_date_time
    import capo_mediaconvert.types.hls_progressive_write_hls_manifest
    import capo_mediaconvert.types.hls_segment_control
    import capo_mediaconvert.types.hls_segment_length_control
    import capo_mediaconvert.types.hls_stream_inf_resolution
    import capo_mediaconvert.types.hls_target_duration_compatibility_mode
    import capo_mediaconvert.types.hls_timed_metadata_id3_frame


class HlsGroupSettings(TypedDict, closed=True):
    ad_markers: NotRequired[
        "capo_mediaconvert.types.__list_of_hls_ad_markers.__listOfHlsAdMarkers"
    ]
    """Choose one or more ad marker types to decorate your Apple HLS manifest. This setting does not determine whether SCTE-35 markers appear in the outputs themselves."""
    additional_manifests: NotRequired[
        "capo_mediaconvert.types.__list_of_hls_additional_manifest.__listOfHlsAdditionalManifest"
    ]
    """By default, the service creates one top-level .m3u8 HLS manifest for each HLS output group in your job. This default manifest references every output in the output group. To create additional top-level manifests that reference a subset of the outputs in the output group, specify a list of them here."""
    audio_only_header: NotRequired[
        "capo_mediaconvert.types.hls_audio_only_header.HlsAudioOnlyHeader"
    ]
    """Ignore this setting unless you are using FairPlay DRM with Verimatrix and you encounter playback issues. Keep the default value, Include, to output audio-only headers. Choose Exclude to remove the audio-only headers from your audio segments."""
    base_url: NotRequired["capo_mediaconvert.types.__string.__string"]
    """A partial URI prefix that will be prepended to each output in the media .m3u8 file. Can be used if base manifest is delivered from a different URL than the main .m3u8 file."""
    caption_language_mappings: NotRequired[
        "capo_mediaconvert.types.__list_of_hls_caption_language_mapping.__listOfHlsCaptionLanguageMapping"
    ]
    """Language to be used on Caption outputs"""
    caption_language_setting: NotRequired[
        "capo_mediaconvert.types.hls_caption_language_setting.HlsCaptionLanguageSetting"
    ]
    """Applies only to 608 Embedded output captions. Insert: Include CLOSED-CAPTIONS lines in the manifest. Specify at least one language in the CC1 Language Code field. One CLOSED-CAPTION line is added for each Language Code you specify. Make sure to specify the languages in the order in which they appear in the original source (if the source is embedded format) or the order of the caption selectors (if the source is other than embedded). Otherwise, languages in the manifest will not match up properly with the output captions. None: Include CLOSED-CAPTIONS=NONE line in the manifest. Omit: Omit any CLOSED-CAPTIONS line from the manifest."""
    caption_segment_length_control: NotRequired[
        "capo_mediaconvert.types.hls_caption_segment_length_control.HlsCaptionSegmentLengthControl"
    ]
    """Set Caption segment length control to Match video to create caption segments that align with the video segments from the first video output in this output group. For example, if the video segments are 2 seconds long, your WebVTT segments will also be 2 seconds long. Keep the default setting, Large segments to create caption segments that are 300 seconds long."""
    client_cache: NotRequired["capo_mediaconvert.types.hls_client_cache.HlsClientCache"]
    """Disable this setting only when your workflow requires the #EXT-X-ALLOW-CACHE:no tag. Otherwise, keep the default value Enabled and control caching in your video distribution set up. For example, use the Cache-Control http header."""
    codec_specification: NotRequired[
        "capo_mediaconvert.types.hls_codec_specification.HlsCodecSpecification"
    ]
    """Specification to use (RFC-6381 or the default RFC-4281) during m3u8 playlist generation."""
    destination: NotRequired[
        "capo_mediaconvert.types.__string_pattern_s3.__stringPatternS3"
    ]
    """Use Destination to specify the S3 output location and the output filename base. Destination accepts format identifiers. If you do not specify the base filename in the URI, the service will use the filename of the input file. If your job has multiple inputs, the service uses the filename of the first input file."""
    destination_settings: NotRequired[
        "capo_mediaconvert.types.destination_settings.DestinationSettings"
    ]
    """Settings associated with the destination. Will vary based on the type of destination"""
    directory_structure: NotRequired[
        "capo_mediaconvert.types.hls_directory_structure.HlsDirectoryStructure"
    ]
    """Indicates whether segments should be placed in subdirectories."""
    encryption: NotRequired[
        "capo_mediaconvert.types.hls_encryption_settings.HlsEncryptionSettings"
    ]
    """DRM settings."""
    final_segment_fill: NotRequired[
        "capo_mediaconvert.types.hls_final_segment_fill.HlsFinalSegmentFill"
    ]
    """Specify what MediaConvert does when your input ends partway through a segment, so that the final segment of each output in this output group would be shorter than the others. To write the final segment even when it is shorter: Keep the default value, Disabled. To make every segment the same length: Choose Black. MediaConvert completes the final segment of each output in this output group with black video, so every segment has the full segment length and your outputs can be longer than your input by up to one segment length. To also complete the audio with silence, set Audio duration to Match video duration for your audio outputs. Captions end where your input ends. If your input is shorter than one segment, MediaConvert writes one full segment. When your input ends exactly at the end of a segment, MediaConvert doesn't add a segment. To make every segment the same length with a still picture: Choose Last frame. MediaConvert completes the final segment of each output in this output group by repeating the last picture of your input, so every segment has the full segment length and your outputs can be longer than your input by up to one segment length. To also complete the audio with silence, set Audio duration to Match video duration for your audio outputs. Captions end where your input ends. If your input is shorter than one segment, MediaConvert writes one full segment. When your input ends exactly at the end of a segment, MediaConvert doesn't add a segment. Black and Last frame have the following requirements: - Segment length control: Choose Exact. - Segment control: Keep the default value, Segmented files. - Minimum final segment length: Leave blank. - Video outputs: Include at least one video output. Use AVC (H.264) or HEVC (H.265) for every video output. Video passthrough and Dolby Vision aren't supported. - GOP structure: For every video output, set GOP mode control to Specified frames or Specified seconds, and choose a GOP size that divides evenly into your segment length. Set Closed GOP cadence to 1. Set Scene change detection to Disabled. - Frame rates: Choose output frame rates that give the same segment duration, such as 30 and 15, or 25 and 50. 29.97 and 59.94 give the same segment duration only when your segment length is 16 seconds or less. - Captions: Sidecar caption outputs aren't supported. Embedded and burn-in captions are supported. - Several inputs: MediaConvert completes the final segment after the last input ends. Your inputs play as they do without Final segment fill. - Output groups: You can choose a different value for Final segment fill in each output group of your job. Output groups that keep the default value, Disabled, are not changed. - Accelerated transcoding isn't supported. Automated ABR isn't supported."""
    image_based_trick_play: NotRequired[
        "capo_mediaconvert.types.hls_image_based_trick_play.HlsImageBasedTrickPlay"
    ]
    """Specify whether MediaConvert generates images for trick play. Keep the default value, None, to not generate any images. Choose Thumbnail to generate tiled thumbnails. Choose Thumbnail and full frame to generate tiled thumbnails and full-resolution images of single frames. Choose Advanced to customize thumbnail and tile settings for a single trick play variant. Choose Variants to specify multiple trick play variants, each with its own thumbnail and tile settings. MediaConvert creates a child manifest for each set of images that you generate and adds corresponding entries to the parent manifest. A common application for these images is Roku trick mode. The thumbnails and full-frame images that MediaConvert creates with this feature are compatible with this Roku specification: https://developer.roku.com/docs/developer-program/media-playback/trick-mode/hls-and-dash.md"""
    image_based_trick_play_settings: NotRequired[
        "capo_mediaconvert.types.hls_image_based_trick_play_settings.HlsImageBasedTrickPlaySettings"
    ]
    """Tile and thumbnail settings applicable when imageBasedTrickPlay is ADVANCED"""
    image_based_trick_play_variants: NotRequired[
        "capo_mediaconvert.types.__list_of_hls_image_based_trick_play_variant.__listOfHlsImageBasedTrickPlayVariant"
    ]
    """Specify multiple image-based trick play variants. Each entry creates a separate set of JPEG tile images with its own resolution, tile layout, and cadence settings. Set imageBasedTrickPlay to VARIANTS when using this setting."""
    manifest_compression: NotRequired[
        "capo_mediaconvert.types.hls_manifest_compression.HlsManifestCompression"
    ]
    """When set to GZIP, compresses HLS playlist."""
    manifest_duration_format: NotRequired[
        "capo_mediaconvert.types.hls_manifest_duration_format.HlsManifestDurationFormat"
    ]
    """Indicates whether the output manifest should use floating point values for segment duration."""
    min_final_segment_length: NotRequired[
        "capo_mediaconvert.types.__double_min0_max2147483647.__doubleMin0Max2147483647"
    ]
    """Keep this setting at the default value of 0, unless you are troubleshooting a problem with how devices play back the end of your video asset. If you know that player devices are hanging on the final segment of your video because the length of your final segment is too short, use this setting to specify a minimum final segment length, in seconds. Choose a value that is greater than or equal to 1 and less than your segment length. When you specify a value for this setting, the encoder will combine any final segment that is shorter than the length that you specify with the previous segment. For example, your segment length is 3 seconds and your final segment is .5 seconds without a minimum final segment length; when you set the minimum final segment length to 1, your final segment is 3.5 seconds."""
    min_segment_length: NotRequired[
        "capo_mediaconvert.types.__integer_min0_max2147483647.__integerMin0Max2147483647"
    ]
    """When set, Minimum Segment Size is enforced by looking ahead and back within the specified range for a nearby avail and extending the segment size if needed."""
    output_selection: NotRequired[
        "capo_mediaconvert.types.hls_output_selection.HlsOutputSelection"
    ]
    """Indicates whether the .m3u8 manifest file should be generated for this HLS output group."""
    program_date_time: NotRequired[
        "capo_mediaconvert.types.hls_program_date_time.HlsProgramDateTime"
    ]
    """Includes or excludes EXT-X-PROGRAM-DATE-TIME tag in .m3u8 manifest files. The value is calculated as follows: either the program date and time are initialized using the input timecode source, or the time is initialized using the input timecode source and the date is initialized using the timestamp_offset."""
    program_date_time_period: NotRequired[
        "capo_mediaconvert.types.__integer_min0_max3600.__integerMin0Max3600"
    ]
    """Period of insertion of EXT-X-PROGRAM-DATE-TIME entry, in seconds."""
    progressive_write_hls_manifest: NotRequired[
        "capo_mediaconvert.types.hls_progressive_write_hls_manifest.HlsProgressiveWriteHlsManifest"
    ]
    """Specify whether MediaConvert generates HLS manifests while your job is running or when your job is complete. To generate HLS manifests while your job is running: Choose Enabled. Use if you want to play back your content as soon as it's available. MediaConvert writes the parent and child manifests after the first three media segments are written to your destination S3 bucket. It then writes new updated manifests after each additional segment is written. The parent manifest includes the latest BANDWIDTH and AVERAGE-BANDWIDTH attributes, and child manifests include the latest available media segment. When your job completes, the final child playlists include an EXT-X-ENDLIST tag. To generate HLS manifests only when your job completes: Choose Disabled."""
    segment_control: NotRequired[
        "capo_mediaconvert.types.hls_segment_control.HlsSegmentControl"
    ]
    """When set to SINGLE_FILE, emits program as a single media resource (.ts) file, uses #EXT-X-BYTERANGE tags to index segment for playback."""
    segment_length: NotRequired[
        "capo_mediaconvert.types.__integer_min1_max2147483647.__integerMin1Max2147483647"
    ]
    """Specify the length, in whole seconds, of each segment. When you don't specify a value, MediaConvert defaults to 10. Related settings: Use Segment length control to specify whether the encoder enforces this value strictly. Use Segment control to specify whether MediaConvert creates separate segment files or one content file that has metadata to mark the segment boundaries."""
    segment_length_control: NotRequired[
        "capo_mediaconvert.types.hls_segment_length_control.HlsSegmentLengthControl"
    ]
    """Specify how you want MediaConvert to determine segment lengths in this output group. To use the exact value that you specify under Segment length: Choose Exact. Note that this might result in additional I-frames in the output GOP. To create segment lengths that are a multiple of the GOP: Choose Multiple of GOP. MediaConvert will round up the segment lengths to match the next GOP boundary. To have MediaConvert automatically determine a segment duration that is a multiple of both the audio packets and the frame rates: Choose Match. When you do, also specify a target segment duration under Segment length. This is useful for some ad-insertion or segment replacement workflows. Note that Match has the following requirements: - Output containers: Include at least one video output and at least one audio output. Audio-only outputs are not supported. - Output frame rate: Follow source is not supported. - Multiple output frame rates: When you specify multiple outputs, we recommend they share a similar frame rate (as in X/3, X/2, X, or 2X). For example: 5, 15, 30 and 60. Or: 25 and 50. (Outputs must share an integer multiple.) - Output audio codec: Specify Advanced Audio Coding (AAC). - Output sample rate: Choose 48kHz."""
    segments_per_subdirectory: NotRequired[
        "capo_mediaconvert.types.__integer_min1_max2147483647.__integerMin1Max2147483647"
    ]
    """Specify the number of segments to write to a subdirectory before starting a new one. You must also set Directory structure to Subdirectory per stream for this setting to have an effect."""
    stream_inf_resolution: NotRequired[
        "capo_mediaconvert.types.hls_stream_inf_resolution.HlsStreamInfResolution"
    ]
    """Include or exclude RESOLUTION attribute for video in EXT-X-STREAM-INF tag of variant manifest."""
    target_duration_compatibility_mode: NotRequired[
        "capo_mediaconvert.types.hls_target_duration_compatibility_mode.HlsTargetDurationCompatibilityMode"
    ]
    r"""When set to LEGACY, the segment target duration is always rounded up to the nearest integer value above its current value in seconds. When set to SPEC\\_COMPLIANT, the segment target duration is rounded up to the nearest integer value if fraction seconds are greater than or equal to 0.5 (>= 0.5) and rounded down if less than 0.5 (< 0.5). You may need to use LEGACY if your client needs to ensure that the target duration is always longer than the actual duration of the segment. Some older players may experience interrupted playback when the actual duration of a track in a segment is longer than the target duration."""
    timed_metadata_id3_frame: NotRequired[
        "capo_mediaconvert.types.hls_timed_metadata_id3_frame.HlsTimedMetadataId3Frame"
    ]
    """Specify the type of the ID3 frame to use for ID3 timestamps in your output. To include ID3 timestamps: Specify PRIV or TDRL and set ID3 metadata to Passthrough. To exclude ID3 timestamps: Set ID3 timestamp frame type to None."""
    timed_metadata_id3_period: NotRequired[
        "capo_mediaconvert.types.__integer_min_negative2147483648_max2147483647.__integerMinNegative2147483648Max2147483647"
    ]
    """Specify the interval in seconds to write ID3 timestamps in your output. The first timestamp starts at the output timecode and date, and increases incrementally with each ID3 timestamp. To use the default interval of 10 seconds: Leave blank. To include this metadata in your output: Set ID3 timestamp frame type to PRIV or TDRL, and set ID3 metadata to Passthrough."""
    timestamp_delta_milliseconds: NotRequired[
        "capo_mediaconvert.types.__integer_min_negative2147483648_max2147483647.__integerMinNegative2147483648Max2147483647"
    ]
    """Provides an extra millisecond delta offset to fine tune the timestamps."""


# --- restJson1 ser/de ---
def _serialize_json(value: HlsGroupSettings) -> dict:
    out: dict = {}
    if "ad_markers" in value:
        import capo_mediaconvert.types.__list_of_hls_ad_markers

        out["adMarkers"] = (
            capo_mediaconvert.types.__list_of_hls_ad_markers._serialize_json(
                value["ad_markers"]
            )
        )
    if "additional_manifests" in value:
        import capo_mediaconvert.types.__list_of_hls_additional_manifest

        out["additionalManifests"] = (
            capo_mediaconvert.types.__list_of_hls_additional_manifest._serialize_json(
                value["additional_manifests"]
            )
        )
    if "audio_only_header" in value:
        import capo_mediaconvert.types.hls_audio_only_header

        out["audioOnlyHeader"] = (
            capo_mediaconvert.types.hls_audio_only_header._serialize_json(
                value["audio_only_header"]
            )
        )
    if "base_url" in value:
        out["baseUrl"] = value["base_url"]
    if "caption_language_mappings" in value:
        import capo_mediaconvert.types.__list_of_hls_caption_language_mapping

        out["captionLanguageMappings"] = (
            capo_mediaconvert.types.__list_of_hls_caption_language_mapping._serialize_json(
                value["caption_language_mappings"]
            )
        )
    if "caption_language_setting" in value:
        import capo_mediaconvert.types.hls_caption_language_setting

        out["captionLanguageSetting"] = (
            capo_mediaconvert.types.hls_caption_language_setting._serialize_json(
                value["caption_language_setting"]
            )
        )
    if "caption_segment_length_control" in value:
        import capo_mediaconvert.types.hls_caption_segment_length_control

        out["captionSegmentLengthControl"] = (
            capo_mediaconvert.types.hls_caption_segment_length_control._serialize_json(
                value["caption_segment_length_control"]
            )
        )
    if "client_cache" in value:
        import capo_mediaconvert.types.hls_client_cache

        out["clientCache"] = capo_mediaconvert.types.hls_client_cache._serialize_json(
            value["client_cache"]
        )
    if "codec_specification" in value:
        import capo_mediaconvert.types.hls_codec_specification

        out["codecSpecification"] = (
            capo_mediaconvert.types.hls_codec_specification._serialize_json(
                value["codec_specification"]
            )
        )
    if "destination" in value:
        out["destination"] = value["destination"]
    if "destination_settings" in value:
        import capo_mediaconvert.types.destination_settings

        out["destinationSettings"] = (
            capo_mediaconvert.types.destination_settings._serialize_json(
                value["destination_settings"]
            )
        )
    if "directory_structure" in value:
        import capo_mediaconvert.types.hls_directory_structure

        out["directoryStructure"] = (
            capo_mediaconvert.types.hls_directory_structure._serialize_json(
                value["directory_structure"]
            )
        )
    if "encryption" in value:
        import capo_mediaconvert.types.hls_encryption_settings

        out["encryption"] = (
            capo_mediaconvert.types.hls_encryption_settings._serialize_json(
                value["encryption"]
            )
        )
    if "final_segment_fill" in value:
        import capo_mediaconvert.types.hls_final_segment_fill

        out["finalSegmentFill"] = (
            capo_mediaconvert.types.hls_final_segment_fill._serialize_json(
                value["final_segment_fill"]
            )
        )
    if "image_based_trick_play" in value:
        import capo_mediaconvert.types.hls_image_based_trick_play

        out["imageBasedTrickPlay"] = (
            capo_mediaconvert.types.hls_image_based_trick_play._serialize_json(
                value["image_based_trick_play"]
            )
        )
    if "image_based_trick_play_settings" in value:
        import capo_mediaconvert.types.hls_image_based_trick_play_settings

        out["imageBasedTrickPlaySettings"] = (
            capo_mediaconvert.types.hls_image_based_trick_play_settings._serialize_json(
                value["image_based_trick_play_settings"]
            )
        )
    if "image_based_trick_play_variants" in value:
        import capo_mediaconvert.types.__list_of_hls_image_based_trick_play_variant

        out["imageBasedTrickPlayVariants"] = (
            capo_mediaconvert.types.__list_of_hls_image_based_trick_play_variant._serialize_json(
                value["image_based_trick_play_variants"]
            )
        )
    if "manifest_compression" in value:
        import capo_mediaconvert.types.hls_manifest_compression

        out["manifestCompression"] = (
            capo_mediaconvert.types.hls_manifest_compression._serialize_json(
                value["manifest_compression"]
            )
        )
    if "manifest_duration_format" in value:
        import capo_mediaconvert.types.hls_manifest_duration_format

        out["manifestDurationFormat"] = (
            capo_mediaconvert.types.hls_manifest_duration_format._serialize_json(
                value["manifest_duration_format"]
            )
        )
    if "min_final_segment_length" in value:
        out["minFinalSegmentLength"] = (
            "NaN"
            if value["min_final_segment_length"] != value["min_final_segment_length"]
            else "Infinity"
            if value["min_final_segment_length"] == float("inf")
            else "-Infinity"
            if value["min_final_segment_length"] == float("-inf")
            else value["min_final_segment_length"]
        )
    if "min_segment_length" in value:
        out["minSegmentLength"] = value["min_segment_length"]
    if "output_selection" in value:
        import capo_mediaconvert.types.hls_output_selection

        out["outputSelection"] = (
            capo_mediaconvert.types.hls_output_selection._serialize_json(
                value["output_selection"]
            )
        )
    if "program_date_time" in value:
        import capo_mediaconvert.types.hls_program_date_time

        out["programDateTime"] = (
            capo_mediaconvert.types.hls_program_date_time._serialize_json(
                value["program_date_time"]
            )
        )
    if "program_date_time_period" in value:
        out["programDateTimePeriod"] = value["program_date_time_period"]
    if "progressive_write_hls_manifest" in value:
        import capo_mediaconvert.types.hls_progressive_write_hls_manifest

        out["progressiveWriteHlsManifest"] = (
            capo_mediaconvert.types.hls_progressive_write_hls_manifest._serialize_json(
                value["progressive_write_hls_manifest"]
            )
        )
    if "segment_control" in value:
        import capo_mediaconvert.types.hls_segment_control

        out["segmentControl"] = (
            capo_mediaconvert.types.hls_segment_control._serialize_json(
                value["segment_control"]
            )
        )
    if "segment_length" in value:
        out["segmentLength"] = value["segment_length"]
    if "segment_length_control" in value:
        import capo_mediaconvert.types.hls_segment_length_control

        out["segmentLengthControl"] = (
            capo_mediaconvert.types.hls_segment_length_control._serialize_json(
                value["segment_length_control"]
            )
        )
    if "segments_per_subdirectory" in value:
        out["segmentsPerSubdirectory"] = value["segments_per_subdirectory"]
    if "stream_inf_resolution" in value:
        import capo_mediaconvert.types.hls_stream_inf_resolution

        out["streamInfResolution"] = (
            capo_mediaconvert.types.hls_stream_inf_resolution._serialize_json(
                value["stream_inf_resolution"]
            )
        )
    if "target_duration_compatibility_mode" in value:
        import capo_mediaconvert.types.hls_target_duration_compatibility_mode

        out["targetDurationCompatibilityMode"] = (
            capo_mediaconvert.types.hls_target_duration_compatibility_mode._serialize_json(
                value["target_duration_compatibility_mode"]
            )
        )
    if "timed_metadata_id3_frame" in value:
        import capo_mediaconvert.types.hls_timed_metadata_id3_frame

        out["timedMetadataId3Frame"] = (
            capo_mediaconvert.types.hls_timed_metadata_id3_frame._serialize_json(
                value["timed_metadata_id3_frame"]
            )
        )
    if "timed_metadata_id3_period" in value:
        out["timedMetadataId3Period"] = value["timed_metadata_id3_period"]
    if "timestamp_delta_milliseconds" in value:
        out["timestampDeltaMilliseconds"] = value["timestamp_delta_milliseconds"]
    return out


def _deserialize_json(data: dict) -> HlsGroupSettings:
    out: HlsGroupSettings = {}  # type: ignore[typeddict-item]
    if data.get("adMarkers") is not None:
        import capo_mediaconvert.types.__list_of_hls_ad_markers

        out["ad_markers"] = (
            capo_mediaconvert.types.__list_of_hls_ad_markers._deserialize_json(
                data["adMarkers"]
            )
        )
    if data.get("additionalManifests") is not None:
        import capo_mediaconvert.types.__list_of_hls_additional_manifest

        out["additional_manifests"] = (
            capo_mediaconvert.types.__list_of_hls_additional_manifest._deserialize_json(
                data["additionalManifests"]
            )
        )
    if data.get("audioOnlyHeader") is not None:
        import capo_mediaconvert.types.hls_audio_only_header

        out["audio_only_header"] = (
            capo_mediaconvert.types.hls_audio_only_header._deserialize_json(
                data["audioOnlyHeader"]
            )
        )
    if data.get("baseUrl") is not None:
        out["base_url"] = data["baseUrl"]
    if data.get("captionLanguageMappings") is not None:
        import capo_mediaconvert.types.__list_of_hls_caption_language_mapping

        out["caption_language_mappings"] = (
            capo_mediaconvert.types.__list_of_hls_caption_language_mapping._deserialize_json(
                data["captionLanguageMappings"]
            )
        )
    if data.get("captionLanguageSetting") is not None:
        import capo_mediaconvert.types.hls_caption_language_setting

        out["caption_language_setting"] = (
            capo_mediaconvert.types.hls_caption_language_setting._deserialize_json(
                data["captionLanguageSetting"]
            )
        )
    if data.get("captionSegmentLengthControl") is not None:
        import capo_mediaconvert.types.hls_caption_segment_length_control

        out["caption_segment_length_control"] = (
            capo_mediaconvert.types.hls_caption_segment_length_control._deserialize_json(
                data["captionSegmentLengthControl"]
            )
        )
    if data.get("clientCache") is not None:
        import capo_mediaconvert.types.hls_client_cache

        out["client_cache"] = (
            capo_mediaconvert.types.hls_client_cache._deserialize_json(
                data["clientCache"]
            )
        )
    if data.get("codecSpecification") is not None:
        import capo_mediaconvert.types.hls_codec_specification

        out["codec_specification"] = (
            capo_mediaconvert.types.hls_codec_specification._deserialize_json(
                data["codecSpecification"]
            )
        )
    if data.get("destination") is not None:
        out["destination"] = data["destination"]
    if data.get("destinationSettings") is not None:
        import capo_mediaconvert.types.destination_settings

        out["destination_settings"] = (
            capo_mediaconvert.types.destination_settings._deserialize_json(
                data["destinationSettings"]
            )
        )
    if data.get("directoryStructure") is not None:
        import capo_mediaconvert.types.hls_directory_structure

        out["directory_structure"] = (
            capo_mediaconvert.types.hls_directory_structure._deserialize_json(
                data["directoryStructure"]
            )
        )
    if data.get("encryption") is not None:
        import capo_mediaconvert.types.hls_encryption_settings

        out["encryption"] = (
            capo_mediaconvert.types.hls_encryption_settings._deserialize_json(
                data["encryption"]
            )
        )
    if data.get("finalSegmentFill") is not None:
        import capo_mediaconvert.types.hls_final_segment_fill

        out["final_segment_fill"] = (
            capo_mediaconvert.types.hls_final_segment_fill._deserialize_json(
                data["finalSegmentFill"]
            )
        )
    if data.get("imageBasedTrickPlay") is not None:
        import capo_mediaconvert.types.hls_image_based_trick_play

        out["image_based_trick_play"] = (
            capo_mediaconvert.types.hls_image_based_trick_play._deserialize_json(
                data["imageBasedTrickPlay"]
            )
        )
    if data.get("imageBasedTrickPlaySettings") is not None:
        import capo_mediaconvert.types.hls_image_based_trick_play_settings

        out["image_based_trick_play_settings"] = (
            capo_mediaconvert.types.hls_image_based_trick_play_settings._deserialize_json(
                data["imageBasedTrickPlaySettings"]
            )
        )
    if data.get("imageBasedTrickPlayVariants") is not None:
        import capo_mediaconvert.types.__list_of_hls_image_based_trick_play_variant

        out["image_based_trick_play_variants"] = (
            capo_mediaconvert.types.__list_of_hls_image_based_trick_play_variant._deserialize_json(
                data["imageBasedTrickPlayVariants"]
            )
        )
    if data.get("manifestCompression") is not None:
        import capo_mediaconvert.types.hls_manifest_compression

        out["manifest_compression"] = (
            capo_mediaconvert.types.hls_manifest_compression._deserialize_json(
                data["manifestCompression"]
            )
        )
    if data.get("manifestDurationFormat") is not None:
        import capo_mediaconvert.types.hls_manifest_duration_format

        out["manifest_duration_format"] = (
            capo_mediaconvert.types.hls_manifest_duration_format._deserialize_json(
                data["manifestDurationFormat"]
            )
        )
    if data.get("minFinalSegmentLength") is not None:
        out["min_final_segment_length"] = float(data["minFinalSegmentLength"])
    if data.get("minSegmentLength") is not None:
        out["min_segment_length"] = data["minSegmentLength"]
    if data.get("outputSelection") is not None:
        import capo_mediaconvert.types.hls_output_selection

        out["output_selection"] = (
            capo_mediaconvert.types.hls_output_selection._deserialize_json(
                data["outputSelection"]
            )
        )
    if data.get("programDateTime") is not None:
        import capo_mediaconvert.types.hls_program_date_time

        out["program_date_time"] = (
            capo_mediaconvert.types.hls_program_date_time._deserialize_json(
                data["programDateTime"]
            )
        )
    if data.get("programDateTimePeriod") is not None:
        out["program_date_time_period"] = data["programDateTimePeriod"]
    if data.get("progressiveWriteHlsManifest") is not None:
        import capo_mediaconvert.types.hls_progressive_write_hls_manifest

        out["progressive_write_hls_manifest"] = (
            capo_mediaconvert.types.hls_progressive_write_hls_manifest._deserialize_json(
                data["progressiveWriteHlsManifest"]
            )
        )
    if data.get("segmentControl") is not None:
        import capo_mediaconvert.types.hls_segment_control

        out["segment_control"] = (
            capo_mediaconvert.types.hls_segment_control._deserialize_json(
                data["segmentControl"]
            )
        )
    if data.get("segmentLength") is not None:
        out["segment_length"] = data["segmentLength"]
    if data.get("segmentLengthControl") is not None:
        import capo_mediaconvert.types.hls_segment_length_control

        out["segment_length_control"] = (
            capo_mediaconvert.types.hls_segment_length_control._deserialize_json(
                data["segmentLengthControl"]
            )
        )
    if data.get("segmentsPerSubdirectory") is not None:
        out["segments_per_subdirectory"] = data["segmentsPerSubdirectory"]
    if data.get("streamInfResolution") is not None:
        import capo_mediaconvert.types.hls_stream_inf_resolution

        out["stream_inf_resolution"] = (
            capo_mediaconvert.types.hls_stream_inf_resolution._deserialize_json(
                data["streamInfResolution"]
            )
        )
    if data.get("targetDurationCompatibilityMode") is not None:
        import capo_mediaconvert.types.hls_target_duration_compatibility_mode

        out["target_duration_compatibility_mode"] = (
            capo_mediaconvert.types.hls_target_duration_compatibility_mode._deserialize_json(
                data["targetDurationCompatibilityMode"]
            )
        )
    if data.get("timedMetadataId3Frame") is not None:
        import capo_mediaconvert.types.hls_timed_metadata_id3_frame

        out["timed_metadata_id3_frame"] = (
            capo_mediaconvert.types.hls_timed_metadata_id3_frame._deserialize_json(
                data["timedMetadataId3Frame"]
            )
        )
    if data.get("timedMetadataId3Period") is not None:
        out["timed_metadata_id3_period"] = data["timedMetadataId3Period"]
    if data.get("timestampDeltaMilliseconds") is not None:
        out["timestamp_delta_milliseconds"] = data["timestampDeltaMilliseconds"]
    return out
