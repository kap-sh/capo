"""Generated from Smithy shape ``com.amazonaws.workspaces#ModelErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.model_error

ModelErrorList: TypeAlias = list["capo_workspaces.types.model_error.ModelError"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ModelErrorList:
    import capo_workspaces.types.model_error

    out: ModelErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workspaces.types.model_error._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ModelErrorList:
    import capo_workspaces.types.model_error

    out: ModelErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workspaces.types.model_error._deserialize_cbor(item))
    return out
