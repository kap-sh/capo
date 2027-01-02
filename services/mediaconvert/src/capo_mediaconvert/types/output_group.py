"""Generated from Smithy shape ``com.amazonaws.mediaconvert#OutputGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__list_of_output
    import capo_mediaconvert.types.__string
    import capo_mediaconvert.types.__string_max2048
    import capo_mediaconvert.types.automated_encoding_settings
    import capo_mediaconvert.types.output_group_settings


class OutputGroup(TypedDict, closed=True):
    automated_encoding_settings: NotRequired[
        "capo_mediaconvert.types.automated_encoding_settings.AutomatedEncodingSettings"
    ]
    """Use automated encoding to have MediaConvert choose your encoding settings for you, based on characteristics of your input video."""
    custom_name: NotRequired["capo_mediaconvert.types.__string.__string"]
    """Use Custom Group Name to specify a name for the output group. This value is displayed on the console and can make your job settings JSON more human-readable. It does not affect your outputs. Use up to twelve characters that are either letters, numbers, spaces, or underscores."""
    name: NotRequired["capo_mediaconvert.types.__string_max2048.__stringMax2048"]
    """Name of the output group"""
    output_group_settings: NotRequired[
        "capo_mediaconvert.types.output_group_settings.OutputGroupSettings"
    ]
    """Output Group settings, including type"""
    outputs: NotRequired["capo_mediaconvert.types.__list_of_output.__listOfOutput"]
    """This object holds groups of encoding settings, one group of settings per output."""


# --- restJson1 ser/de ---
def _serialize_json(value: OutputGroup) -> dict:
    out: dict = {}
    if "automated_encoding_settings" in value:
        import capo_mediaconvert.types.automated_encoding_settings

        out["automatedEncodingSettings"] = (
            capo_mediaconvert.types.automated_encoding_settings._serialize_json(
                value["automated_encoding_settings"]
            )
        )
    if "custom_name" in value:
        out["customName"] = value["custom_name"]
    if "name" in value:
        out["name"] = value["name"]
    if "output_group_settings" in value:
        import capo_mediaconvert.types.output_group_settings

        out["outputGroupSettings"] = (
            capo_mediaconvert.types.output_group_settings._serialize_json(
                value["output_group_settings"]
            )
        )
    if "outputs" in value:
        import capo_mediaconvert.types.__list_of_output

        out["outputs"] = capo_mediaconvert.types.__list_of_output._serialize_json(
            value["outputs"]
        )
    return out


def _deserialize_json(data: dict) -> OutputGroup:
    out: OutputGroup = {}  # type: ignore[typeddict-item]
    if data.get("automatedEncodingSettings") is not None:
        import capo_mediaconvert.types.automated_encoding_settings

        out["automated_encoding_settings"] = (
            capo_mediaconvert.types.automated_encoding_settings._deserialize_json(
                data["automatedEncodingSettings"]
            )
        )
    if data.get("customName") is not None:
        out["custom_name"] = data["customName"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("outputGroupSettings") is not None:
        import capo_mediaconvert.types.output_group_settings

        out["output_group_settings"] = (
            capo_mediaconvert.types.output_group_settings._deserialize_json(
                data["outputGroupSettings"]
            )
        )
    if data.get("outputs") is not None:
        import capo_mediaconvert.types.__list_of_output

        out["outputs"] = capo_mediaconvert.types.__list_of_output._deserialize_json(
            data["outputs"]
        )
    return out
