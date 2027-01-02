"""Generated from Smithy shape ``com.amazonaws.medialive#InputSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__integer_min1_max5
    import capo_medialive.types.__integer_min32_max8191
    import capo_medialive.types.__list_of_audio_selector
    import capo_medialive.types.__list_of_caption_selector
    import capo_medialive.types.input_deblock_filter
    import capo_medialive.types.input_denoise_filter
    import capo_medialive.types.input_filter
    import capo_medialive.types.input_source_end_behavior
    import capo_medialive.types.network_input_settings
    import capo_medialive.types.smpte2038_data_preference
    import capo_medialive.types.video_selector


class InputSettings(TypedDict, closed=True):
    audio_selectors: NotRequired[
        "capo_medialive.types.__list_of_audio_selector.__listOfAudioSelector"
    ]
    """Used to select the audio stream to decode for inputs that have multiple available."""
    caption_selectors: NotRequired[
        "capo_medialive.types.__list_of_caption_selector.__listOfCaptionSelector"
    ]
    """Used to select the caption input to use for inputs that have multiple available."""
    deblock_filter: NotRequired[
        "capo_medialive.types.input_deblock_filter.InputDeblockFilter"
    ]
    """Enable or disable the deblock filter when filtering."""
    denoise_filter: NotRequired[
        "capo_medialive.types.input_denoise_filter.InputDenoiseFilter"
    ]
    """Enable or disable the denoise filter when filtering."""
    filter_strength: NotRequired[
        "capo_medialive.types.__integer_min1_max5.__integerMin1Max5"
    ]
    """Adjusts the magnitude of filtering from 1 (minimal) to 5 (strongest)."""
    input_filter: NotRequired["capo_medialive.types.input_filter.InputFilter"]
    """Turns on the filter for this input. MPEG-2 inputs have the deblocking filter enabled by default. 1) auto - filtering will be applied depending on input type/quality 2) disabled - no filtering will be applied to the input 3) forced - filtering will be applied regardless of input type"""
    network_input_settings: NotRequired[
        "capo_medialive.types.network_input_settings.NetworkInputSettings"
    ]
    """Input settings."""
    scte35_pid: NotRequired[
        "capo_medialive.types.__integer_min32_max8191.__integerMin32Max8191"
    ]
    """PID from which to read SCTE-35 messages. If left undefined, EML will select the first SCTE-35 PID found in the input."""
    smpte2038_data_preference: NotRequired[
        "capo_medialive.types.smpte2038_data_preference.Smpte2038DataPreference"
    ]
    """Specifies whether to extract applicable ancillary data from a SMPTE-2038 source in this input. Applicable data types are captions, timecode, AFD, and SCTE-104 messages. - PREFER: Extract from SMPTE-2038 if present in this input, otherwise extract from another source (if any). - IGNORE: Never extract any ancillary data from SMPTE-2038."""
    source_end_behavior: NotRequired[
        "capo_medialive.types.input_source_end_behavior.InputSourceEndBehavior"
    ]
    """Loop input if it is a file. This allows a file input to be streamed indefinitely."""
    video_selector: NotRequired["capo_medialive.types.video_selector.VideoSelector"]
    """Informs which video elementary stream to decode for input types that have multiple available."""


# --- restJson1 ser/de ---
def _serialize_json(value: InputSettings) -> dict:
    out: dict = {}
    if "audio_selectors" in value:
        import capo_medialive.types.__list_of_audio_selector

        out["audioSelectors"] = (
            capo_medialive.types.__list_of_audio_selector._serialize_json(
                value["audio_selectors"]
            )
        )
    if "caption_selectors" in value:
        import capo_medialive.types.__list_of_caption_selector

        out["captionSelectors"] = (
            capo_medialive.types.__list_of_caption_selector._serialize_json(
                value["caption_selectors"]
            )
        )
    if "deblock_filter" in value:
        import capo_medialive.types.input_deblock_filter

        out["deblockFilter"] = (
            capo_medialive.types.input_deblock_filter._serialize_json(
                value["deblock_filter"]
            )
        )
    if "denoise_filter" in value:
        import capo_medialive.types.input_denoise_filter

        out["denoiseFilter"] = (
            capo_medialive.types.input_denoise_filter._serialize_json(
                value["denoise_filter"]
            )
        )
    if "filter_strength" in value:
        out["filterStrength"] = value["filter_strength"]
    if "input_filter" in value:
        import capo_medialive.types.input_filter

        out["inputFilter"] = capo_medialive.types.input_filter._serialize_json(
            value["input_filter"]
        )
    if "network_input_settings" in value:
        import capo_medialive.types.network_input_settings

        out["networkInputSettings"] = (
            capo_medialive.types.network_input_settings._serialize_json(
                value["network_input_settings"]
            )
        )
    if "scte35_pid" in value:
        out["scte35Pid"] = value["scte35_pid"]
    if "smpte2038_data_preference" in value:
        import capo_medialive.types.smpte2038_data_preference

        out["smpte2038DataPreference"] = (
            capo_medialive.types.smpte2038_data_preference._serialize_json(
                value["smpte2038_data_preference"]
            )
        )
    if "source_end_behavior" in value:
        import capo_medialive.types.input_source_end_behavior

        out["sourceEndBehavior"] = (
            capo_medialive.types.input_source_end_behavior._serialize_json(
                value["source_end_behavior"]
            )
        )
    if "video_selector" in value:
        import capo_medialive.types.video_selector

        out["videoSelector"] = capo_medialive.types.video_selector._serialize_json(
            value["video_selector"]
        )
    return out


def _deserialize_json(data: dict) -> InputSettings:
    out: InputSettings = {}  # type: ignore[typeddict-item]
    if data.get("audioSelectors") is not None:
        import capo_medialive.types.__list_of_audio_selector

        out["audio_selectors"] = (
            capo_medialive.types.__list_of_audio_selector._deserialize_json(
                data["audioSelectors"]
            )
        )
    if data.get("captionSelectors") is not None:
        import capo_medialive.types.__list_of_caption_selector

        out["caption_selectors"] = (
            capo_medialive.types.__list_of_caption_selector._deserialize_json(
                data["captionSelectors"]
            )
        )
    if data.get("deblockFilter") is not None:
        import capo_medialive.types.input_deblock_filter

        out["deblock_filter"] = (
            capo_medialive.types.input_deblock_filter._deserialize_json(
                data["deblockFilter"]
            )
        )
    if data.get("denoiseFilter") is not None:
        import capo_medialive.types.input_denoise_filter

        out["denoise_filter"] = (
            capo_medialive.types.input_denoise_filter._deserialize_json(
                data["denoiseFilter"]
            )
        )
    if data.get("filterStrength") is not None:
        out["filter_strength"] = data["filterStrength"]
    if data.get("inputFilter") is not None:
        import capo_medialive.types.input_filter

        out["input_filter"] = capo_medialive.types.input_filter._deserialize_json(
            data["inputFilter"]
        )
    if data.get("networkInputSettings") is not None:
        import capo_medialive.types.network_input_settings

        out["network_input_settings"] = (
            capo_medialive.types.network_input_settings._deserialize_json(
                data["networkInputSettings"]
            )
        )
    if data.get("scte35Pid") is not None:
        out["scte35_pid"] = data["scte35Pid"]
    if data.get("smpte2038DataPreference") is not None:
        import capo_medialive.types.smpte2038_data_preference

        out["smpte2038_data_preference"] = (
            capo_medialive.types.smpte2038_data_preference._deserialize_json(
                data["smpte2038DataPreference"]
            )
        )
    if data.get("sourceEndBehavior") is not None:
        import capo_medialive.types.input_source_end_behavior

        out["source_end_behavior"] = (
            capo_medialive.types.input_source_end_behavior._deserialize_json(
                data["sourceEndBehavior"]
            )
        )
    if data.get("videoSelector") is not None:
        import capo_medialive.types.video_selector

        out["video_selector"] = capo_medialive.types.video_selector._deserialize_json(
            data["videoSelector"]
        )
    return out
