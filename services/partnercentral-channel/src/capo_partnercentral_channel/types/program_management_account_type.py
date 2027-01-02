"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ProgramManagementAccountType``."""

from typing import Literal, TypeAlias, cast

ProgramManagementAccountType: TypeAlias = Literal[
    "RESALE_BILLING_TRANSFER",
    "MANAGED_SERVICES",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ProgramManagementAccountType) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> ProgramManagementAccountType:
    return cast(ProgramManagementAccountType, data)
