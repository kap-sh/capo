"""Generated from Smithy shape ``com.amazonaws.voiceid#SpeakerEnrollmentJobSummaries``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_voice_id.types.speaker_enrollment_job_summary

SpeakerEnrollmentJobSummaries: TypeAlias = list[
    "capo_voice_id.types.speaker_enrollment_job_summary.SpeakerEnrollmentJobSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> SpeakerEnrollmentJobSummaries:
    import capo_voice_id.types.speaker_enrollment_job_summary

    out: SpeakerEnrollmentJobSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_voice_id.types.speaker_enrollment_job_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out


def _redact_sensitive(value: SpeakerEnrollmentJobSummaries) -> list[Any]:
    import capo_voice_id.types.speaker_enrollment_job_summary

    return [
        capo_voice_id.types.speaker_enrollment_job_summary._redact_sensitive(item)
        for item in value
    ]
