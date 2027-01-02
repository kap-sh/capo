"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#UpdateReplicaStatusType``."""

from typing import Literal, TypeAlias

UpdateReplicaStatusType: TypeAlias = Literal[
    "ACTIVE",
    "INACTIVE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateReplicaStatusType) -> str:
    return value
