"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ImageType``."""

from typing import Literal, TypeAlias, cast

ImageType: TypeAlias = Literal[
    "AMI",
    "DOCKER",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> ImageType:
    return cast(ImageType, data)
