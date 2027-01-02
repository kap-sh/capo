"""Generated from Smithy shape ``com.amazonaws.codepipeline#ActionStateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codepipeline.types.action_state

ActionStateList: TypeAlias = list["capo_codepipeline.types.action_state.ActionState"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ActionStateList:
    import capo_codepipeline.types.action_state

    out: ActionStateList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codepipeline.types.action_state._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ActionStateList:
    import capo_codepipeline.types.action_state

    out: ActionStateList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codepipeline.types.action_state._deserialize_cbor(item))
    return out
