"""Generated from Smithy shape ``com.amazonaws.sagemaker#GlobalInferenceGatewayMemberFilterName``."""

from typing import Literal, TypeAlias, cast

"""The attribute to filter on when you call `ListInferenceGateways`."""
GlobalInferenceGatewayMemberFilterName: TypeAlias = Literal[
    "Status",
    "ClusterArn",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GlobalInferenceGatewayMemberFilterName) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> GlobalInferenceGatewayMemberFilterName:
    return cast(GlobalInferenceGatewayMemberFilterName, data)
