"""Generated from Smithy shape ``com.amazonaws.polly#DeleteVoiceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_polly.types.custom_voice_id


class DeleteVoiceInput(TypedDict, closed=True):
    voice_id: "capo_polly.types.custom_voice_id.CustomVoiceId"
    """<p>The ID of the custom voice to delete, for example, <code>vc-9a8fa85dd3</code>. You can't specify the ARN of the voice.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteVoiceInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteVoiceInput:
    out: DeleteVoiceInput = {}  # type: ignore[typeddict-item]
    if data.get("VoiceId") is not None:
        out["voice_id"] = data["VoiceId"]
    else:
        out["voice_id"] = ""
    return out
