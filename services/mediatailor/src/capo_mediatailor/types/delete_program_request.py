"""Generated from Smithy shape ``com.amazonaws.mediatailor#DeleteProgramRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__string


class DeleteProgramRequest(TypedDict, closed=True):
    channel_name: "capo_mediatailor.types.__string.__string"
    """<p>The name of the channel.</p>"""
    program_name: "capo_mediatailor.types.__string.__string"
    """<p>The name of the program.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteProgramRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteProgramRequest:
    out: DeleteProgramRequest = {}  # type: ignore[typeddict-item]
    if data.get("ChannelName") is not None:
        out["channel_name"] = data["ChannelName"]
    else:
        out["channel_name"] = ""
    if data.get("ProgramName") is not None:
        out["program_name"] = data["ProgramName"]
    else:
        out["program_name"] = ""
    return out
