"""Generated from Smithy shape ``com.amazonaws.polly#VoiceCreationData``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_polly.types.recording_list


class VoiceCreationData(TypedDict, closed=True):
    recordings: "capo_polly.types.recording_list.RecordingList"
    """<p>The recordings of the speaker. Each recording specifies its audio format and its audio source.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: VoiceCreationData) -> dict:
    out: dict = {}
    import capo_polly.types.recording_list

    out["Recordings"] = capo_polly.types.recording_list._serialize_json(
        value["recordings"]
    )
    return out


def _deserialize_json(data: dict) -> VoiceCreationData:
    out: VoiceCreationData = {}  # type: ignore[typeddict-item]
    if data.get("Recordings") is not None:
        import capo_polly.types.recording_list

        out["recordings"] = capo_polly.types.recording_list._deserialize_json(
            data["Recordings"]
        )
    else:
        out["recordings"] = []
    return out


def _redact_sensitive(value: VoiceCreationData) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "recordings" in value:
        import capo_polly.types.recording_list

        out["recordings"] = capo_polly.types.recording_list._redact_sensitive(
            value["recordings"]
        )
    return out
