"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#SecurityGroupNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces_instances.types.security_group_name

SecurityGroupNames: TypeAlias = list[
    "capo_workspaces_instances.types.security_group_name.SecurityGroupName"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SecurityGroupNames) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SecurityGroupNames) -> list:
    return list(value)
