"""Generated from Smithy shape ``com.amazonaws.mediaconvert#H265DynamicSubGop``."""

from typing import Literal, TypeAlias, cast

"""Choose Adaptive to improve subjective video quality for high-motion content. This will cause the service to use fewer B-frames (which infer information based on other frames) for high-motion portions of the video and more B-frames for low-motion portions. The maximum number of B-frames is limited by the value you provide for the setting B frames between reference frames. How MediaConvert applies Adaptive depends on your output frame rate. At 30 fps and below, MediaConvert uses at most 3 B-frames, even when you specify a larger value for B frames between reference frames. Above 30 fps, consecutive frames are similar enough that varying the B-frame count costs more bits than it saves, so MediaConvert keeps the B-frame count you specified and Adaptive has no effect. To always use the B-frame count you specify, choose Static."""
H265DynamicSubGop: TypeAlias = Literal[
    "ADAPTIVE",
    "STATIC",
]


# --- restJson1 ser/de ---
def _serialize_json(value: H265DynamicSubGop) -> str:
    return value


def _deserialize_json(data: str) -> H265DynamicSubGop:
    return cast(H265DynamicSubGop, data)
