"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#SecurityGroupIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces_instances.types.security_group_id

SecurityGroupIds: TypeAlias = list[
    "capo_workspaces_instances.types.security_group_id.SecurityGroupId"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SecurityGroupIds) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SecurityGroupIds) -> list:
    return list(value)
