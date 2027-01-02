"""Generated from Smithy shape ``com.amazonaws.mediaconvert#Av1SceneChangeDetect``."""

from typing import Literal, TypeAlias, cast

"""Keep the default value, Enabled, to have MediaConvert insert I-frames at scene changes that it automatically detects, which improves video quality. Choose Disabled if you need a strictly fixed keyframe cadence instead. With AV1, MediaConvert doesn't support Transition detection. Transition detection is accepted for backward compatibility but behaves exactly the same as Enabled, so we recommend that you use Enabled instead. It also keeps the QVBR requirement it has for other codecs: if you choose Transition detection in an AV1 output, Rate control mode must be QVBR. Choose Enabled to get the same result with any rate control mode."""
Av1SceneChangeDetect: TypeAlias = Literal[
    "DISABLED",
    "ENABLED",
    "TRANSITION_DETECTION",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Av1SceneChangeDetect) -> str:
    return value


def _deserialize_json(data: str) -> Av1SceneChangeDetect:
    return cast(Av1SceneChangeDetect, data)
