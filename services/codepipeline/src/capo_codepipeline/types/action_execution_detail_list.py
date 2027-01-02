"""Generated from Smithy shape ``com.amazonaws.codepipeline#ActionExecutionDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codepipeline.types.action_execution_detail

ActionExecutionDetailList: TypeAlias = list[
    "capo_codepipeline.types.action_execution_detail.ActionExecutionDetail"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ActionExecutionDetailList:
    import capo_codepipeline.types.action_execution_detail

    out: ActionExecutionDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codepipeline.types.action_execution_detail._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ActionExecutionDetailList:
    import capo_codepipeline.types.action_execution_detail

    out: ActionExecutionDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codepipeline.types.action_execution_detail._deserialize_cbor(item)
        )
    return out
