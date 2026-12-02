"""Generated from Smithy shape ``com.amazonaws.sagemaker#GlobalInferenceGatewayMemberStatus``."""

from typing import Literal, TypeAlias, cast

"""The status of an in-cluster inference gateway in a global inference gateway. This status describes the membership in the global inference gateway, not the health of the in-cluster inference gateway."""
GlobalInferenceGatewayMemberStatus: TypeAlias = Literal[
    "ADDING",
    "ACTIVE",
    "REMOVING",
    "FAILED",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GlobalInferenceGatewayMemberStatus) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> GlobalInferenceGatewayMemberStatus:
    return cast(GlobalInferenceGatewayMemberStatus, data)
