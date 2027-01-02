"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfProbeInputFile``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.probe_input_file

__listOfProbeInputFile: TypeAlias = list[
    "capo_mediaconvert.types.probe_input_file.ProbeInputFile"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfProbeInputFile) -> list:
    import capo_mediaconvert.types.probe_input_file

    out: list = []
    for item in value:
        out.append(capo_mediaconvert.types.probe_input_file._serialize_json(item))
    return out
