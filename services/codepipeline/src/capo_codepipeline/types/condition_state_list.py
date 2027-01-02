"""Generated from Smithy shape ``com.amazonaws.codepipeline#ConditionStateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codepipeline.types.condition_state

ConditionStateList: TypeAlias = list[
    "capo_codepipeline.types.condition_state.ConditionState"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ConditionStateList:
    import capo_codepipeline.types.condition_state

    out: ConditionStateList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codepipeline.types.condition_state._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ConditionStateList:
    import capo_codepipeline.types.condition_state

    out: ConditionStateList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codepipeline.types.condition_state._deserialize_cbor(item))
    return out
