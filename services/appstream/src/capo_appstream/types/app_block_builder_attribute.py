"""Generated from Smithy shape ``com.amazonaws.appstream#AppBlockBuilderAttribute``."""

from typing import Literal, TypeAlias

AppBlockBuilderAttribute: TypeAlias = Literal[
    "IAM_ROLE_ARN",
    "ACCESS_ENDPOINTS",
    "VPC_CONFIGURATION_SECURITY_GROUP_IDS",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AppBlockBuilderAttribute) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AppBlockBuilderAttribute) -> str:
    return value
