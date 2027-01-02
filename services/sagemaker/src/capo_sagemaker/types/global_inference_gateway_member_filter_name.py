"""Generated from Smithy shape ``com.amazonaws.sagemaker#GlobalInferenceGatewayMemberFilterName``."""

from typing import Literal, TypeAlias

"""The attribute to filter on when you call `ListInferenceGateways`."""
GlobalInferenceGatewayMemberFilterName: TypeAlias = Literal[
    "Status",
    "ClusterArn",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GlobalInferenceGatewayMemberFilterName) -> str:
    return value
