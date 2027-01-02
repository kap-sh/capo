"""Generated from Smithy shape ``com.amazonaws.secretsmanager#ReplicaRestrictionType``."""

from typing import Literal, TypeAlias

ReplicaRestrictionType: TypeAlias = Literal[
    "SameOrg",
    "NoRestriction",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ReplicaRestrictionType) -> str:
    return value
