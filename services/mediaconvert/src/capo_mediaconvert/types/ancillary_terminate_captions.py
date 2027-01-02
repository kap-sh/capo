"""Generated from Smithy shape ``com.amazonaws.mediaconvert#AncillaryTerminateCaptions``."""

from typing import Literal, TypeAlias, cast

"""By default, the service terminates any unterminated captions at the end of each input. If you want the caption to continue onto your next input, disable this setting."""
AncillaryTerminateCaptions: TypeAlias = Literal[
    "END_OF_INPUT",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AncillaryTerminateCaptions) -> str:
    return value


def _deserialize_json(data: str) -> AncillaryTerminateCaptions:
    return cast(AncillaryTerminateCaptions, data)
