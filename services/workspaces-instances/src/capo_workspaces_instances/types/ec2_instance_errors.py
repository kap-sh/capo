"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#EC2InstanceErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces_instances.types.ec2_instance_error

EC2InstanceErrors: TypeAlias = list[
    "capo_workspaces_instances.types.ec2_instance_error.EC2InstanceError"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> EC2InstanceErrors:
    import capo_workspaces_instances.types.ec2_instance_error

    out: EC2InstanceErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces_instances.types.ec2_instance_error._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> EC2InstanceErrors:
    import capo_workspaces_instances.types.ec2_instance_error

    out: EC2InstanceErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces_instances.types.ec2_instance_error._deserialize_cbor(item)
        )
    return out
