"""Generated from Smithy shape ``com.amazonaws.connect#VoicemailInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.number_of_voicemails


class VoicemailInfo(TypedDict, closed=True):
    number_of_voicemails: NotRequired[
        "capo_connect.types.number_of_voicemails.NumberOfVoicemails"
    ]
    """<p>The number of voicemails recorded for the contact. Valid range is 1-3.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: VoicemailInfo) -> dict:
    out: dict = {}
    if "number_of_voicemails" in value:
        out["NumberOfVoicemails"] = value["number_of_voicemails"]
    return out


def deserialize_json(data: dict) -> VoicemailInfo:
    out: VoicemailInfo = {}  # type: ignore[typeddict-item]
    if data.get("NumberOfVoicemails") is not None:
        out["number_of_voicemails"] = data["NumberOfVoicemails"]
    return out
