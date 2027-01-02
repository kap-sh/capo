"""Generated from Smithy shape ``com.amazonaws.mediaconvert#Mpeg2ParControl``."""

from typing import Literal, TypeAlias, cast

"""Optional. Specify how the service determines the pixel aspect ratio (PAR) for this output. The default behavior, Follow source, uses the PAR from your input video for your output. To specify a different PAR in the console, choose any value other than Follow source. When you choose SPECIFIED for this setting, you must also specify values for the parNumerator and parDenominator settings."""
Mpeg2ParControl: TypeAlias = Literal[
    "INITIALIZE_FROM_SOURCE",
    "SPECIFIED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Mpeg2ParControl) -> str:
    return value


def _deserialize_json(data: str) -> Mpeg2ParControl:
    return cast(Mpeg2ParControl, data)
