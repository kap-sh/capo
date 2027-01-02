"""Generated from Smithy shape ``com.amazonaws.voiceid#FraudsterRegistrationJobSummaries``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_voice_id.types.fraudster_registration_job_summary

FraudsterRegistrationJobSummaries: TypeAlias = list[
    "capo_voice_id.types.fraudster_registration_job_summary.FraudsterRegistrationJobSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> FraudsterRegistrationJobSummaries:
    import capo_voice_id.types.fraudster_registration_job_summary

    out: FraudsterRegistrationJobSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_voice_id.types.fraudster_registration_job_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out


def _redact_sensitive(value: FraudsterRegistrationJobSummaries) -> list[Any]:
    import capo_voice_id.types.fraudster_registration_job_summary

    return [
        capo_voice_id.types.fraudster_registration_job_summary._redact_sensitive(item)
        for item in value
    ]
