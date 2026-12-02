"""Generated from Smithy shape ``com.amazonaws.sagemaker#GlobalInferenceGatewayStatus``."""

from typing import Literal, TypeAlias, cast

"""The status of a global inference gateway."""
GlobalInferenceGatewayStatus: TypeAlias = Literal[
    "CREATING",
    "ACTIVE",
    "UPDATING",
    "DELETING",
    "FAILED",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GlobalInferenceGatewayStatus) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> GlobalInferenceGatewayStatus:
    return cast(GlobalInferenceGatewayStatus, data)
