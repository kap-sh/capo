"""Generated from Smithy shape ``com.amazonaws.mediaconvert#ProbeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__list_of_probe_input_file


class ProbeRequest(TypedDict, closed=True):
    input_files: NotRequired[
        "capo_mediaconvert.types.__list_of_probe_input_file.__listOfProbeInputFile"
    ]
    """Specify a media file to probe."""


# --- restJson1 ser/de ---
def serialize_json(value: ProbeRequest) -> dict:
    out: dict = {}
    if "input_files" in value:
        import capo_mediaconvert.types.__list_of_probe_input_file

        out["inputFiles"] = (
            capo_mediaconvert.types.__list_of_probe_input_file.serialize_json(
                value["input_files"]
            )
        )
    return out
