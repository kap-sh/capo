"""Generated from Smithy shape ``com.amazonaws.codepipeline#ActionTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codepipeline.types.action_type

ActionTypeList: TypeAlias = list["capo_codepipeline.types.action_type.ActionType"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ActionTypeList:
    import capo_codepipeline.types.action_type

    out: ActionTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codepipeline.types.action_type._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ActionTypeList:
    import capo_codepipeline.types.action_type

    out: ActionTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codepipeline.types.action_type._deserialize_cbor(item))
    return out
