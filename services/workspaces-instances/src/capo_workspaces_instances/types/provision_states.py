"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#ProvisionStates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces_instances.types.provision_state_enum

ProvisionStates: TypeAlias = list[
    "capo_workspaces_instances.types.provision_state_enum.ProvisionStateEnum"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ProvisionStates) -> list:
    import capo_workspaces_instances.types.provision_state_enum

    out: list = []
    for item in value:
        out.append(
            capo_workspaces_instances.types.provision_state_enum._serialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ProvisionStates) -> list:
    import capo_workspaces_instances.types.provision_state_enum

    out: list = []
    for item in value:
        out.append(
            capo_workspaces_instances.types.provision_state_enum._serialize_cbor(item)
        )
    return out
