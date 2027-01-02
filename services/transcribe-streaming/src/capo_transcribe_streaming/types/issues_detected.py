"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#IssuesDetected``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.issue_detected

IssuesDetected: TypeAlias = list[
    "capo_transcribe_streaming.types.issue_detected.IssueDetected"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IssuesDetected:
    import capo_transcribe_streaming.types.issue_detected

    out: IssuesDetected = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_transcribe_streaming.types.issue_detected._deserialize_json(item)
        )
    return out
