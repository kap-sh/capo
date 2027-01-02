"""Generated from Smithy shape ``com.amazonaws.codepipeline#RuleExecutionDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codepipeline.types.rule_execution_detail

RuleExecutionDetailList: TypeAlias = list[
    "capo_codepipeline.types.rule_execution_detail.RuleExecutionDetail"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RuleExecutionDetailList:
    import capo_codepipeline.types.rule_execution_detail

    out: RuleExecutionDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codepipeline.types.rule_execution_detail._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RuleExecutionDetailList:
    import capo_codepipeline.types.rule_execution_detail

    out: RuleExecutionDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codepipeline.types.rule_execution_detail._deserialize_cbor(item)
        )
    return out
