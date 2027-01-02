"""Generated from Smithy shape ``com.amazonaws.voiceid#FraudsterSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_voice_id.types.fraudster_summary

FraudsterSummaries: TypeAlias = list[
    "capo_voice_id.types.fraudster_summary.FraudsterSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> FraudsterSummaries:
    import capo_voice_id.types.fraudster_summary

    out: FraudsterSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_voice_id.types.fraudster_summary._deserialize_aws_json_1_0(item)
        )
    return out
