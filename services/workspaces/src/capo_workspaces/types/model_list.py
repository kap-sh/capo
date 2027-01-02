"""Generated from Smithy shape ``com.amazonaws.workspaces#ModelList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.model

ModelList: TypeAlias = list["capo_workspaces.types.model.Model"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ModelList:
    import capo_workspaces.types.model

    out: ModelList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workspaces.types.model._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ModelList:
    import capo_workspaces.types.model

    out: ModelList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workspaces.types.model._deserialize_cbor(item))
    return out
