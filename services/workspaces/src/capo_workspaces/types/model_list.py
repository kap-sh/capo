"""Generated from Smithy shape ``com.amazonaws.workspaces#ModelList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.model

ModelList: TypeAlias = list["capo_workspaces.types.model.Model"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ModelList) -> list:
    import capo_workspaces.types.model

    out: list = []
    for item in value:
        out.append(capo_workspaces.types.model.serialize_aws_json_1_1(item))
    return out


def deserialize_aws_json_1_1(data: list) -> ModelList:
    import capo_workspaces.types.model

    out: ModelList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workspaces.types.model.deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ModelList) -> list:
    import capo_workspaces.types.model

    out: list = []
    for item in value:
        out.append(capo_workspaces.types.model.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> ModelList:
    import capo_workspaces.types.model

    out: ModelList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workspaces.types.model.deserialize_cbor(item))
    return out
