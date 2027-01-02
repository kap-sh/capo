"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#BatchUpdateBillScenarioCommitmentModificationErrorCode``."""

from typing import Literal, TypeAlias, cast

BatchUpdateBillScenarioCommitmentModificationErrorCode: TypeAlias = Literal[
    "BAD_REQUEST",
    "NOT_FOUND",
    "CONFLICT",
    "INTERNAL_SERVER_ERROR",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(
    data: str,
) -> BatchUpdateBillScenarioCommitmentModificationErrorCode:
    return cast(BatchUpdateBillScenarioCommitmentModificationErrorCode, data)
