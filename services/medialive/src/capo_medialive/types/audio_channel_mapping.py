"""Generated from Smithy shape ``com.amazonaws.medialive#AudioChannelMapping``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__integer_min0_max7
    import capo_medialive.types.__list_of_input_channel_level


class AudioChannelMapping(TypedDict, closed=True):
    input_channel_levels: NotRequired[
        "capo_medialive.types.__list_of_input_channel_level.__listOfInputChannelLevel"
    ]
    """Indices and gain values for each input channel that should be remixed into this output channel."""
    output_channel: NotRequired[
        "capo_medialive.types.__integer_min0_max7.__integerMin0Max7"
    ]
    """The index of the output channel being produced."""


# --- restJson1 ser/de ---
def _serialize_json(value: AudioChannelMapping) -> dict:
    out: dict = {}
    if "input_channel_levels" in value:
        import capo_medialive.types.__list_of_input_channel_level

        out["inputChannelLevels"] = (
            capo_medialive.types.__list_of_input_channel_level._serialize_json(
                value["input_channel_levels"]
            )
        )
    if "output_channel" in value:
        out["outputChannel"] = value["output_channel"]
    return out


def _deserialize_json(data: dict) -> AudioChannelMapping:
    out: AudioChannelMapping = {}  # type: ignore[typeddict-item]
    if data.get("inputChannelLevels") is not None:
        import capo_medialive.types.__list_of_input_channel_level

        out["input_channel_levels"] = (
            capo_medialive.types.__list_of_input_channel_level._deserialize_json(
                data["inputChannelLevels"]
            )
        )
    if data.get("outputChannel") is not None:
        out["output_channel"] = data["outputChannel"]
    return out
