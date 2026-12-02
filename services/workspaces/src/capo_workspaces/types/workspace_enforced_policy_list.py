"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspaceEnforcedPolicyList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.workspace_enforced_policy

WorkspaceEnforcedPolicyList: TypeAlias = list[
    "capo_workspaces.types.workspace_enforced_policy.WorkspaceEnforcedPolicy"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: WorkspaceEnforcedPolicyList) -> list:
    import capo_workspaces.types.workspace_enforced_policy

    out: list = []
    for item in value:
        out.append(
            capo_workspaces.types.workspace_enforced_policy.serialize_aws_json_1_1(item)
        )
    return out


def deserialize_aws_json_1_1(data: list) -> WorkspaceEnforcedPolicyList:
    import capo_workspaces.types.workspace_enforced_policy

    out: WorkspaceEnforcedPolicyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.workspace_enforced_policy.deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: WorkspaceEnforcedPolicyList) -> list:
    import capo_workspaces.types.workspace_enforced_policy

    out: list = []
    for item in value:
        out.append(capo_workspaces.types.workspace_enforced_policy.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> WorkspaceEnforcedPolicyList:
    import capo_workspaces.types.workspace_enforced_policy

    out: WorkspaceEnforcedPolicyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.workspace_enforced_policy.deserialize_cbor(item)
        )
    return out


def redact_sensitive(value: WorkspaceEnforcedPolicyList) -> list[Any]:
    import capo_workspaces.types.workspace_enforced_policy

    return [
        capo_workspaces.types.workspace_enforced_policy.redact_sensitive(item)
        for item in value
    ]
