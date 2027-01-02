"""Generated from Smithy shape ``com.amazonaws.medialive#AbWatermarkingFrequencyMode``."""

from typing import Literal, TypeAlias, cast

"""The frequency mode for watermark embedding. Controls how embedding_frequency and initial_offset parameters are interpreted."""
AbWatermarkingFrequencyMode: TypeAlias = Literal[
    "FRAMES",
    "MILLISECONDS",
    "NONE",
    "PERIODICAL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AbWatermarkingFrequencyMode) -> str:
    return value


def _deserialize_json(data: str) -> AbWatermarkingFrequencyMode:
    return cast(AbWatermarkingFrequencyMode, data)
