"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#TagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces_instances.types.tag

TagList: TypeAlias = list["capo_workspaces_instances.types.tag.Tag"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TagList) -> list:
    import capo_workspaces_instances.types.tag

    out: list = []
    for item in value:
        out.append(capo_workspaces_instances.types.tag._serialize_aws_json_1_0(item))
    return out


def _deserialize_aws_json_1_0(data: list) -> TagList:
    import capo_workspaces_instances.types.tag

    out: TagList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workspaces_instances.types.tag._deserialize_aws_json_1_0(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TagList) -> list:
    import capo_workspaces_instances.types.tag

    out: list = []
    for item in value:
        out.append(capo_workspaces_instances.types.tag._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> TagList:
    import capo_workspaces_instances.types.tag

    out: TagList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workspaces_instances.types.tag._deserialize_cbor(item))
    return out
