"""Generated from Smithy shape ``com.amazonaws.workspaces#ModificationStateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.modification_state

ModificationStateList: TypeAlias = list[
    "capo_workspaces.types.modification_state.ModificationState"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ModificationStateList:
    import capo_workspaces.types.modification_state

    out: ModificationStateList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.modification_state._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ModificationStateList:
    import capo_workspaces.types.modification_state

    out: ModificationStateList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workspaces.types.modification_state._deserialize_cbor(item))
    return out
