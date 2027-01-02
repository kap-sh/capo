"""Generated from Smithy shape ``com.amazonaws.polly#RecordingList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_polly.types.recording

RecordingList: TypeAlias = list["capo_polly.types.recording.Recording"]


# --- restJson1 ser/de ---
def _serialize_json(value: RecordingList) -> list:
    import capo_polly.types.recording

    out: list = []
    for item in value:
        out.append(capo_polly.types.recording._serialize_json(item))
    return out


def _deserialize_json(data: list) -> RecordingList:
    import capo_polly.types.recording

    out: RecordingList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_polly.types.recording._deserialize_json(item))
    return out


def _redact_sensitive(value: RecordingList) -> list[Any]:
    import capo_polly.types.recording

    return [capo_polly.types.recording._redact_sensitive(item) for item in value]
