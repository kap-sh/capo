"""Generated from Smithy shape ``com.amazonaws.codepipeline#StageStateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codepipeline.types.stage_state

StageStateList: TypeAlias = list["capo_codepipeline.types.stage_state.StageState"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> StageStateList:
    import capo_codepipeline.types.stage_state

    out: StageStateList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codepipeline.types.stage_state._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> StageStateList:
    import capo_codepipeline.types.stage_state

    out: StageStateList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codepipeline.types.stage_state._deserialize_cbor(item))
    return out
