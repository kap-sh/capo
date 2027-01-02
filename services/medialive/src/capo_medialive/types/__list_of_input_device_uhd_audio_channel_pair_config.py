"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfInputDeviceUhdAudioChannelPairConfig``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.input_device_uhd_audio_channel_pair_config

__listOfInputDeviceUhdAudioChannelPairConfig: TypeAlias = list[
    "capo_medialive.types.input_device_uhd_audio_channel_pair_config.InputDeviceUhdAudioChannelPairConfig"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfInputDeviceUhdAudioChannelPairConfig:
    import capo_medialive.types.input_device_uhd_audio_channel_pair_config

    out: __listOfInputDeviceUhdAudioChannelPairConfig = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_medialive.types.input_device_uhd_audio_channel_pair_config._deserialize_json(
                item
            )
        )
    return out
