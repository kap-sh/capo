"""Generated from Smithy shape ``com.amazonaws.kinesis#MinimumThroughputBillingCommitmentInputStatus``."""

from typing import Literal, TypeAlias

MinimumThroughputBillingCommitmentInputStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: MinimumThroughputBillingCommitmentInputStatus,
) -> str:
    return value
