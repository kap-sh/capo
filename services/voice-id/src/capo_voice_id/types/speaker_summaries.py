"""Generated from Smithy shape ``com.amazonaws.voiceid#SpeakerSummaries``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_voice_id.types.speaker_summary

SpeakerSummaries: TypeAlias = list["capo_voice_id.types.speaker_summary.SpeakerSummary"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> SpeakerSummaries:
    import capo_voice_id.types.speaker_summary

    out: SpeakerSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_voice_id.types.speaker_summary._deserialize_aws_json_1_0(item))
    return out


def _redact_sensitive(value: SpeakerSummaries) -> list[Any]:
    import capo_voice_id.types.speaker_summary

    return [
        capo_voice_id.types.speaker_summary._redact_sensitive(item) for item in value
    ]
