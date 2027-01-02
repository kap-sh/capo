"""Generated from Smithy shape ``com.amazonaws.voiceid#OptOutSpeakerResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_voice_id.types.speaker


class OptOutSpeakerResponse(TypedDict, closed=True):
    speaker: NotRequired["capo_voice_id.types.speaker.Speaker"]
    """<p>Details about the opted-out speaker.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> OptOutSpeakerResponse:
    out: OptOutSpeakerResponse = {}  # type: ignore[typeddict-item]
    if data.get("Speaker") is not None:
        import capo_voice_id.types.speaker

        out["speaker"] = capo_voice_id.types.speaker._deserialize_aws_json_1_0(
            data["Speaker"]
        )
    return out


def _redact_sensitive(value: OptOutSpeakerResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "speaker" in value:
        import capo_voice_id.types.speaker

        out["speaker"] = capo_voice_id.types.speaker._redact_sensitive(value["speaker"])
    return out
