"""Generated from Smithy shape ``com.amazonaws.voiceid#FraudDetectionReasons``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_voice_id.types.fraud_detection_reason

FraudDetectionReasons: TypeAlias = list[
    "capo_voice_id.types.fraud_detection_reason.FraudDetectionReason"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> FraudDetectionReasons:
    return [item for item in data if item is not None]
