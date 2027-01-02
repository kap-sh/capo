"""Generated from Smithy shape ``com.amazonaws.medialive#Ac4Settings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__double
    import capo_medialive.types.__list_of_ac4_presentation
    import capo_medialive.types.ac4_center_mix_level
    import capo_medialive.types.ac4_drc_profile
    import capo_medialive.types.ac4_height_downmix_gain
    import capo_medialive.types.ac4_height_downmix_target
    import capo_medialive.types.ac4_stereo_downmix
    import capo_medialive.types.ac4_surround_mix_level


class Ac4Settings(TypedDict, closed=True):
    bitrate: NotRequired["capo_medialive.types.__double.__double"]
    """Average bitrate in bits/second. A single bitrate is shared across all presentations and must be valid for each presentation's coding mode. Leave blank to use the default bitrate for your configuration."""
    dialogue_enhancement_max_gain: NotRequired["capo_medialive.types.__double.__double"]
    """Maximum gain that a decoder may apply for dialogue enhancement, in dB."""
    dynamic_range_compression_flat_panel_tv: NotRequired[
        "capo_medialive.types.ac4_drc_profile.Ac4DrcProfile"
    ]
    """Dolby dynamic range compression profile presented to flat-panel-TV playback devices."""
    dynamic_range_compression_home_theater: NotRequired[
        "capo_medialive.types.ac4_drc_profile.Ac4DrcProfile"
    ]
    """Dolby dynamic range compression profile presented to home-theater playback devices."""
    dynamic_range_compression_portable_headphones: NotRequired[
        "capo_medialive.types.ac4_drc_profile.Ac4DrcProfile"
    ]
    """Dolby dynamic range compression profile presented to portable-headphone playback devices."""
    dynamic_range_compression_portable_speakers: NotRequired[
        "capo_medialive.types.ac4_drc_profile.Ac4DrcProfile"
    ]
    """Dolby dynamic range compression profile presented to portable-speaker playback devices."""
    height_downmix_gain: NotRequired[
        "capo_medialive.types.ac4_height_downmix_gain.Ac4HeightDownmixGain"
    ]
    """Attenuation applied to the height channels when they are folded down, in dB."""
    height_downmix_target: NotRequired[
        "capo_medialive.types.ac4_height_downmix_target.Ac4HeightDownmixTarget"
    ]
    """Selects which channels the height content is folded into when downmixing."""
    lo_ro_center_mix_level: NotRequired[
        "capo_medialive.types.ac4_center_mix_level.Ac4CenterMixLevel"
    ]
    """Left only/Right only center mix level, in dB."""
    lo_ro_surround_mix_level: NotRequired[
        "capo_medialive.types.ac4_surround_mix_level.Ac4SurroundMixLevel"
    ]
    """Left only/Right only surround mix level, in dB."""
    lt_rt_center_mix_level: NotRequired[
        "capo_medialive.types.ac4_center_mix_level.Ac4CenterMixLevel"
    ]
    """Left total/Right total center mix level, in dB."""
    lt_rt_surround_mix_level: NotRequired[
        "capo_medialive.types.ac4_surround_mix_level.Ac4SurroundMixLevel"
    ]
    """Left total/Right total surround mix level, in dB."""
    presentations: NotRequired[
        "capo_medialive.types.__list_of_ac4_presentation.__listOfAc4Presentation"
    ]
    """The AC-4 presentations. A presentation is the complete audio program that playback devices render; it is built on a bed, the program's channel-based audio whose coding mode determines the number and arrangement of channels. Exactly one presentation is supported."""
    stereo_downmix: NotRequired[
        "capo_medialive.types.ac4_stereo_downmix.Ac4StereoDownmix"
    ]
    """Preferred stereo downmix mode."""


# --- restJson1 ser/de ---
def _serialize_json(value: Ac4Settings) -> dict:
    out: dict = {}
    if "bitrate" in value:
        out["bitrate"] = (
            "NaN"
            if value["bitrate"] != value["bitrate"]
            else "Infinity"
            if value["bitrate"] == float("inf")
            else "-Infinity"
            if value["bitrate"] == float("-inf")
            else value["bitrate"]
        )
    if "dialogue_enhancement_max_gain" in value:
        out["dialogueEnhancementMaxGain"] = (
            "NaN"
            if value["dialogue_enhancement_max_gain"]
            != value["dialogue_enhancement_max_gain"]
            else "Infinity"
            if value["dialogue_enhancement_max_gain"] == float("inf")
            else "-Infinity"
            if value["dialogue_enhancement_max_gain"] == float("-inf")
            else value["dialogue_enhancement_max_gain"]
        )
    if "dynamic_range_compression_flat_panel_tv" in value:
        import capo_medialive.types.ac4_drc_profile

        out["dynamicRangeCompressionFlatPanelTv"] = (
            capo_medialive.types.ac4_drc_profile._serialize_json(
                value["dynamic_range_compression_flat_panel_tv"]
            )
        )
    if "dynamic_range_compression_home_theater" in value:
        import capo_medialive.types.ac4_drc_profile

        out["dynamicRangeCompressionHomeTheater"] = (
            capo_medialive.types.ac4_drc_profile._serialize_json(
                value["dynamic_range_compression_home_theater"]
            )
        )
    if "dynamic_range_compression_portable_headphones" in value:
        import capo_medialive.types.ac4_drc_profile

        out["dynamicRangeCompressionPortableHeadphones"] = (
            capo_medialive.types.ac4_drc_profile._serialize_json(
                value["dynamic_range_compression_portable_headphones"]
            )
        )
    if "dynamic_range_compression_portable_speakers" in value:
        import capo_medialive.types.ac4_drc_profile

        out["dynamicRangeCompressionPortableSpeakers"] = (
            capo_medialive.types.ac4_drc_profile._serialize_json(
                value["dynamic_range_compression_portable_speakers"]
            )
        )
    if "height_downmix_gain" in value:
        import capo_medialive.types.ac4_height_downmix_gain

        out["heightDownmixGain"] = (
            capo_medialive.types.ac4_height_downmix_gain._serialize_json(
                value["height_downmix_gain"]
            )
        )
    if "height_downmix_target" in value:
        import capo_medialive.types.ac4_height_downmix_target

        out["heightDownmixTarget"] = (
            capo_medialive.types.ac4_height_downmix_target._serialize_json(
                value["height_downmix_target"]
            )
        )
    if "lo_ro_center_mix_level" in value:
        import capo_medialive.types.ac4_center_mix_level

        out["loRoCenterMixLevel"] = (
            capo_medialive.types.ac4_center_mix_level._serialize_json(
                value["lo_ro_center_mix_level"]
            )
        )
    if "lo_ro_surround_mix_level" in value:
        import capo_medialive.types.ac4_surround_mix_level

        out["loRoSurroundMixLevel"] = (
            capo_medialive.types.ac4_surround_mix_level._serialize_json(
                value["lo_ro_surround_mix_level"]
            )
        )
    if "lt_rt_center_mix_level" in value:
        import capo_medialive.types.ac4_center_mix_level

        out["ltRtCenterMixLevel"] = (
            capo_medialive.types.ac4_center_mix_level._serialize_json(
                value["lt_rt_center_mix_level"]
            )
        )
    if "lt_rt_surround_mix_level" in value:
        import capo_medialive.types.ac4_surround_mix_level

        out["ltRtSurroundMixLevel"] = (
            capo_medialive.types.ac4_surround_mix_level._serialize_json(
                value["lt_rt_surround_mix_level"]
            )
        )
    if "presentations" in value:
        import capo_medialive.types.__list_of_ac4_presentation

        out["presentations"] = (
            capo_medialive.types.__list_of_ac4_presentation._serialize_json(
                value["presentations"]
            )
        )
    if "stereo_downmix" in value:
        import capo_medialive.types.ac4_stereo_downmix

        out["stereoDownmix"] = capo_medialive.types.ac4_stereo_downmix._serialize_json(
            value["stereo_downmix"]
        )
    return out


def _deserialize_json(data: dict) -> Ac4Settings:
    out: Ac4Settings = {}  # type: ignore[typeddict-item]
    if data.get("bitrate") is not None:
        out["bitrate"] = float(data["bitrate"])
    if data.get("dialogueEnhancementMaxGain") is not None:
        out["dialogue_enhancement_max_gain"] = float(data["dialogueEnhancementMaxGain"])
    if data.get("dynamicRangeCompressionFlatPanelTv") is not None:
        import capo_medialive.types.ac4_drc_profile

        out["dynamic_range_compression_flat_panel_tv"] = (
            capo_medialive.types.ac4_drc_profile._deserialize_json(
                data["dynamicRangeCompressionFlatPanelTv"]
            )
        )
    if data.get("dynamicRangeCompressionHomeTheater") is not None:
        import capo_medialive.types.ac4_drc_profile

        out["dynamic_range_compression_home_theater"] = (
            capo_medialive.types.ac4_drc_profile._deserialize_json(
                data["dynamicRangeCompressionHomeTheater"]
            )
        )
    if data.get("dynamicRangeCompressionPortableHeadphones") is not None:
        import capo_medialive.types.ac4_drc_profile

        out["dynamic_range_compression_portable_headphones"] = (
            capo_medialive.types.ac4_drc_profile._deserialize_json(
                data["dynamicRangeCompressionPortableHeadphones"]
            )
        )
    if data.get("dynamicRangeCompressionPortableSpeakers") is not None:
        import capo_medialive.types.ac4_drc_profile

        out["dynamic_range_compression_portable_speakers"] = (
            capo_medialive.types.ac4_drc_profile._deserialize_json(
                data["dynamicRangeCompressionPortableSpeakers"]
            )
        )
    if data.get("heightDownmixGain") is not None:
        import capo_medialive.types.ac4_height_downmix_gain

        out["height_downmix_gain"] = (
            capo_medialive.types.ac4_height_downmix_gain._deserialize_json(
                data["heightDownmixGain"]
            )
        )
    if data.get("heightDownmixTarget") is not None:
        import capo_medialive.types.ac4_height_downmix_target

        out["height_downmix_target"] = (
            capo_medialive.types.ac4_height_downmix_target._deserialize_json(
                data["heightDownmixTarget"]
            )
        )
    if data.get("loRoCenterMixLevel") is not None:
        import capo_medialive.types.ac4_center_mix_level

        out["lo_ro_center_mix_level"] = (
            capo_medialive.types.ac4_center_mix_level._deserialize_json(
                data["loRoCenterMixLevel"]
            )
        )
    if data.get("loRoSurroundMixLevel") is not None:
        import capo_medialive.types.ac4_surround_mix_level

        out["lo_ro_surround_mix_level"] = (
            capo_medialive.types.ac4_surround_mix_level._deserialize_json(
                data["loRoSurroundMixLevel"]
            )
        )
    if data.get("ltRtCenterMixLevel") is not None:
        import capo_medialive.types.ac4_center_mix_level

        out["lt_rt_center_mix_level"] = (
            capo_medialive.types.ac4_center_mix_level._deserialize_json(
                data["ltRtCenterMixLevel"]
            )
        )
    if data.get("ltRtSurroundMixLevel") is not None:
        import capo_medialive.types.ac4_surround_mix_level

        out["lt_rt_surround_mix_level"] = (
            capo_medialive.types.ac4_surround_mix_level._deserialize_json(
                data["ltRtSurroundMixLevel"]
            )
        )
    if data.get("presentations") is not None:
        import capo_medialive.types.__list_of_ac4_presentation

        out["presentations"] = (
            capo_medialive.types.__list_of_ac4_presentation._deserialize_json(
                data["presentations"]
            )
        )
    if data.get("stereoDownmix") is not None:
        import capo_medialive.types.ac4_stereo_downmix

        out["stereo_downmix"] = (
            capo_medialive.types.ac4_stereo_downmix._deserialize_json(
                data["stereoDownmix"]
            )
        )
    return out
