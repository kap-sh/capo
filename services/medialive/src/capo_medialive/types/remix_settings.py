"""Generated from Smithy shape ``com.amazonaws.medialive#RemixSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__integer_min1_max8
    import capo_medialive.types.__integer_min1_max16
    import capo_medialive.types.__list_of_audio_channel_mapping


class RemixSettings(TypedDict, closed=True):
    channel_mappings: NotRequired[
        "capo_medialive.types.__list_of_audio_channel_mapping.__listOfAudioChannelMapping"
    ]
    """Mapping of input channels to output channels, with appropriate gain adjustments."""
    channels_in: NotRequired[
        "capo_medialive.types.__integer_min1_max16.__integerMin1Max16"
    ]
    """Number of input channels to be used."""
    channels_out: NotRequired[
        "capo_medialive.types.__integer_min1_max8.__integerMin1Max8"
    ]
    """Number of output channels to be produced. Valid values: 1, 2, 4, 6, 8"""


# --- restJson1 ser/de ---
def _serialize_json(value: RemixSettings) -> dict:
    out: dict = {}
    if "channel_mappings" in value:
        import capo_medialive.types.__list_of_audio_channel_mapping

        out["channelMappings"] = (
            capo_medialive.types.__list_of_audio_channel_mapping._serialize_json(
                value["channel_mappings"]
            )
        )
    if "channels_in" in value:
        out["channelsIn"] = value["channels_in"]
    if "channels_out" in value:
        out["channelsOut"] = value["channels_out"]
    return out


def _deserialize_json(data: dict) -> RemixSettings:
    out: RemixSettings = {}  # type: ignore[typeddict-item]
    if data.get("channelMappings") is not None:
        import capo_medialive.types.__list_of_audio_channel_mapping

        out["channel_mappings"] = (
            capo_medialive.types.__list_of_audio_channel_mapping._deserialize_json(
                data["channelMappings"]
            )
        )
    if data.get("channelsIn") is not None:
        out["channels_in"] = data["channelsIn"]
    if data.get("channelsOut") is not None:
        out["channels_out"] = data["channelsOut"]
    return out
