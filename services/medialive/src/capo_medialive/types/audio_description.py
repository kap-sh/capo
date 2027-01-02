"""Generated from Smithy shape ``com.amazonaws.medialive#AudioDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__integer_min0_max3
    import capo_medialive.types.__list_of_dash_role_audio
    import capo_medialive.types.__string
    import capo_medialive.types.__string_max255
    import capo_medialive.types.__string_min1_max35
    import capo_medialive.types.audio_codec_settings
    import capo_medialive.types.audio_description_audio_type_control
    import capo_medialive.types.audio_description_language_code_control
    import capo_medialive.types.audio_normalization_settings
    import capo_medialive.types.audio_type
    import capo_medialive.types.audio_watermark_settings
    import capo_medialive.types.dvb_dash_accessibility
    import capo_medialive.types.remix_settings


class AudioDescription(TypedDict, closed=True):
    audio_normalization_settings: NotRequired[
        "capo_medialive.types.audio_normalization_settings.AudioNormalizationSettings"
    ]
    """Advanced audio normalization settings."""
    audio_selector_name: NotRequired["capo_medialive.types.__string.__string"]
    """The name of the AudioSelector used as the source for this AudioDescription."""
    audio_type: NotRequired["capo_medialive.types.audio_type.AudioType"]
    """Applies only if audioTypeControl is useConfigured. The values for audioType are defined in ISO-IEC 13818-1."""
    audio_type_control: NotRequired[
        "capo_medialive.types.audio_description_audio_type_control.AudioDescriptionAudioTypeControl"
    ]
    """Determines how audio type is determined. followInput: If the input contains an ISO 639 audioType, then that value is passed through to the output. If the input contains no ISO 639 audioType, the value in Audio Type is included in the output. useConfigured: The value in Audio Type is included in the output. Note that this field and audioType are both ignored if inputType is broadcasterMixedAd."""
    audio_watermarking_settings: NotRequired[
        "capo_medialive.types.audio_watermark_settings.AudioWatermarkSettings"
    ]
    """Settings to configure one or more solutions that insert audio watermarks in the audio encode"""
    codec_settings: NotRequired[
        "capo_medialive.types.audio_codec_settings.AudioCodecSettings"
    ]
    """Audio codec settings."""
    language_code: NotRequired[
        "capo_medialive.types.__string_min1_max35.__stringMin1Max35"
    ]
    """RFC 5646 language code representing the language of the audio output track. Only used if languageControlMode is useConfigured, or there is no ISO 639 language code specified in the input."""
    language_code_control: NotRequired[
        "capo_medialive.types.audio_description_language_code_control.AudioDescriptionLanguageCodeControl"
    ]
    """Choosing followInput will cause the ISO 639 language code of the output to follow the ISO 639 language code of the input. The languageCode will be used when useConfigured is set, or when followInput is selected but there is no ISO 639 language code specified by the input."""
    name: NotRequired["capo_medialive.types.__string_max255.__stringMax255"]
    """The name of this AudioDescription. Outputs will use this name to uniquely identify this AudioDescription. Description names should be unique within this Live Event."""
    remix_settings: NotRequired["capo_medialive.types.remix_settings.RemixSettings"]
    """Settings that control how input audio channels are remixed into the output audio channels."""
    stream_name: NotRequired["capo_medialive.types.__string.__string"]
    """Used for MS Smooth and Apple HLS outputs. Indicates the name displayed by the player (eg. English, or Director Commentary)."""
    audio_dash_roles: NotRequired[
        "capo_medialive.types.__list_of_dash_role_audio.__listOfDashRoleAudio"
    ]
    """Identifies the DASH roles to assign to this audio output. Applies only when the audio output is configured for DVB DASH accessibility signaling."""
    dvb_dash_accessibility: NotRequired[
        "capo_medialive.types.dvb_dash_accessibility.DvbDashAccessibility"
    ]
    """Identifies DVB DASH accessibility signaling in this audio output. Used in Microsoft Smooth Streaming outputs to signal accessibility information to packagers."""
    arib_dynamic_audio_track: NotRequired[
        "capo_medialive.types.__integer_min0_max3.__integerMin0Max3"
    ]
    """When set to a non-zero value, input audio channel selection and AAC settings will be dynamically updated based on the encoding of 'audio mode' found in ARIB STD B-39 VANC. 0 = disabled, 1 = Track 1, 2 = Track 2, 3 = Forced Stereo."""


# --- restJson1 ser/de ---
def _serialize_json(value: AudioDescription) -> dict:
    out: dict = {}
    if "audio_normalization_settings" in value:
        import capo_medialive.types.audio_normalization_settings

        out["audioNormalizationSettings"] = (
            capo_medialive.types.audio_normalization_settings._serialize_json(
                value["audio_normalization_settings"]
            )
        )
    if "audio_selector_name" in value:
        out["audioSelectorName"] = value["audio_selector_name"]
    if "audio_type" in value:
        import capo_medialive.types.audio_type

        out["audioType"] = capo_medialive.types.audio_type._serialize_json(
            value["audio_type"]
        )
    if "audio_type_control" in value:
        import capo_medialive.types.audio_description_audio_type_control

        out["audioTypeControl"] = (
            capo_medialive.types.audio_description_audio_type_control._serialize_json(
                value["audio_type_control"]
            )
        )
    if "audio_watermarking_settings" in value:
        import capo_medialive.types.audio_watermark_settings

        out["audioWatermarkingSettings"] = (
            capo_medialive.types.audio_watermark_settings._serialize_json(
                value["audio_watermarking_settings"]
            )
        )
    if "codec_settings" in value:
        import capo_medialive.types.audio_codec_settings

        out["codecSettings"] = (
            capo_medialive.types.audio_codec_settings._serialize_json(
                value["codec_settings"]
            )
        )
    if "language_code" in value:
        out["languageCode"] = value["language_code"]
    if "language_code_control" in value:
        import capo_medialive.types.audio_description_language_code_control

        out["languageCodeControl"] = (
            capo_medialive.types.audio_description_language_code_control._serialize_json(
                value["language_code_control"]
            )
        )
    if "name" in value:
        out["name"] = value["name"]
    if "remix_settings" in value:
        import capo_medialive.types.remix_settings

        out["remixSettings"] = capo_medialive.types.remix_settings._serialize_json(
            value["remix_settings"]
        )
    if "stream_name" in value:
        out["streamName"] = value["stream_name"]
    if "audio_dash_roles" in value:
        import capo_medialive.types.__list_of_dash_role_audio

        out["audioDashRoles"] = (
            capo_medialive.types.__list_of_dash_role_audio._serialize_json(
                value["audio_dash_roles"]
            )
        )
    if "dvb_dash_accessibility" in value:
        import capo_medialive.types.dvb_dash_accessibility

        out["dvbDashAccessibility"] = (
            capo_medialive.types.dvb_dash_accessibility._serialize_json(
                value["dvb_dash_accessibility"]
            )
        )
    if "arib_dynamic_audio_track" in value:
        out["aribDynamicAudioTrack"] = value["arib_dynamic_audio_track"]
    return out


def _deserialize_json(data: dict) -> AudioDescription:
    out: AudioDescription = {}  # type: ignore[typeddict-item]
    if data.get("audioNormalizationSettings") is not None:
        import capo_medialive.types.audio_normalization_settings

        out["audio_normalization_settings"] = (
            capo_medialive.types.audio_normalization_settings._deserialize_json(
                data["audioNormalizationSettings"]
            )
        )
    if data.get("audioSelectorName") is not None:
        out["audio_selector_name"] = data["audioSelectorName"]
    if data.get("audioType") is not None:
        import capo_medialive.types.audio_type

        out["audio_type"] = capo_medialive.types.audio_type._deserialize_json(
            data["audioType"]
        )
    if data.get("audioTypeControl") is not None:
        import capo_medialive.types.audio_description_audio_type_control

        out["audio_type_control"] = (
            capo_medialive.types.audio_description_audio_type_control._deserialize_json(
                data["audioTypeControl"]
            )
        )
    if data.get("audioWatermarkingSettings") is not None:
        import capo_medialive.types.audio_watermark_settings

        out["audio_watermarking_settings"] = (
            capo_medialive.types.audio_watermark_settings._deserialize_json(
                data["audioWatermarkingSettings"]
            )
        )
    if data.get("codecSettings") is not None:
        import capo_medialive.types.audio_codec_settings

        out["codec_settings"] = (
            capo_medialive.types.audio_codec_settings._deserialize_json(
                data["codecSettings"]
            )
        )
    if data.get("languageCode") is not None:
        out["language_code"] = data["languageCode"]
    if data.get("languageCodeControl") is not None:
        import capo_medialive.types.audio_description_language_code_control

        out["language_code_control"] = (
            capo_medialive.types.audio_description_language_code_control._deserialize_json(
                data["languageCodeControl"]
            )
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("remixSettings") is not None:
        import capo_medialive.types.remix_settings

        out["remix_settings"] = capo_medialive.types.remix_settings._deserialize_json(
            data["remixSettings"]
        )
    if data.get("streamName") is not None:
        out["stream_name"] = data["streamName"]
    if data.get("audioDashRoles") is not None:
        import capo_medialive.types.__list_of_dash_role_audio

        out["audio_dash_roles"] = (
            capo_medialive.types.__list_of_dash_role_audio._deserialize_json(
                data["audioDashRoles"]
            )
        )
    if data.get("dvbDashAccessibility") is not None:
        import capo_medialive.types.dvb_dash_accessibility

        out["dvb_dash_accessibility"] = (
            capo_medialive.types.dvb_dash_accessibility._deserialize_json(
                data["dvbDashAccessibility"]
            )
        )
    if data.get("aribDynamicAudioTrack") is not None:
        out["arib_dynamic_audio_track"] = data["aribDynamicAudioTrack"]
    return out
