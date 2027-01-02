"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#TagSpecifications``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces_instances.types.tag_specification

TagSpecifications: TypeAlias = list[
    "capo_workspaces_instances.types.tag_specification.TagSpecification"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TagSpecifications) -> list:
    import capo_workspaces_instances.types.tag_specification

    out: list = []
    for item in value:
        out.append(
            capo_workspaces_instances.types.tag_specification._serialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TagSpecifications) -> list:
    import capo_workspaces_instances.types.tag_specification

    out: list = []
    for item in value:
        out.append(
            capo_workspaces_instances.types.tag_specification._serialize_cbor(item)
        )
    return out
