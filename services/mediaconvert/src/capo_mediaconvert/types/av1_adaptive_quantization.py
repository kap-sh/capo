"""Generated from Smithy shape ``com.amazonaws.mediaconvert#Av1AdaptiveQuantization``."""

from typing import Literal, TypeAlias, cast

"""Specify whether MediaConvert applies adaptive quantization in this output. With AV1, adaptive quantization is on or off; there is no strength to choose. Choose Auto to let MediaConvert manage adaptive quantization for you. MediaConvert enables both Spatial adaptive quantization and Temporal adaptive quantization, and you can't specify either one yourself. To choose the filters yourself, set Adaptive quantization to any of the strength values, Low, Medium, High, Higher or Max, and then use the related settings Spatial adaptive quantization and Temporal adaptive quantization. With AV1 these strength values all behave the same, because AV1 adaptive quantization has no strength. If you don't want MediaConvert to do any adaptive quantization in this transcode, set Adaptive quantization to Off. Related settings: The value that you choose here applies to the following settings: Av1SpatialAdaptiveQuantization and Av1TemporalAdaptiveQuantization."""
Av1AdaptiveQuantization: TypeAlias = Literal[
    "OFF",
    "AUTO",
    "LOW",
    "MEDIUM",
    "HIGH",
    "HIGHER",
    "MAX",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Av1AdaptiveQuantization) -> str:
    return value


def _deserialize_json(data: str) -> Av1AdaptiveQuantization:
    return cast(Av1AdaptiveQuantization, data)
