"""Generated from Smithy shape ``com.amazonaws.sagemaker#GlobalInferenceGatewayFilterName``."""

from typing import Literal, TypeAlias

"""The attribute to filter on when you call `ListGlobalInferenceGateways`."""
GlobalInferenceGatewayFilterName: TypeAlias = Literal["Status",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GlobalInferenceGatewayFilterName) -> str:
    return value
