"""Generated from Smithy shape ``com.amazonaws.workspaces#DeletableIamProperty``."""

from typing import Literal, TypeAlias

DeletableIamProperty: TypeAlias = Literal["WORKSPACE_IAM_ROLE_ARN",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeletableIamProperty) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeletableIamProperty) -> str:
    return value
