"""Generated from Smithy shape ``com.amazonaws.polly#CreateVoiceOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_polly.types.voice


class CreateVoiceOutput(TypedDict, closed=True):
    voice: NotRequired["capo_polly.types.voice.Voice"]
    """<p>The new voice, in <code>pending</code> status.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateVoiceOutput) -> dict:
    out: dict = {}
    if "voice" in value:
        import capo_polly.types.voice

        out["Voice"] = capo_polly.types.voice.serialize_json(value["voice"])
    return out


def deserialize_json(data: dict) -> CreateVoiceOutput:
    out: CreateVoiceOutput = {}  # type: ignore[typeddict-item]
    if data.get("Voice") is not None:
        import capo_polly.types.voice

        out["voice"] = capo_polly.types.voice.deserialize_json(data["Voice"])
    return out


def redact_sensitive(value: CreateVoiceOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "voice" in value:
        import capo_polly.types.voice

        out["voice"] = capo_polly.types.voice.redact_sensitive(value["voice"])
    return out
