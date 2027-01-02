"""Generated from Smithy shape ``com.amazonaws.codepipeline#RuleStateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codepipeline.types.rule_state

RuleStateList: TypeAlias = list["capo_codepipeline.types.rule_state.RuleState"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RuleStateList:
    import capo_codepipeline.types.rule_state

    out: RuleStateList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codepipeline.types.rule_state._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RuleStateList:
    import capo_codepipeline.types.rule_state

    out: RuleStateList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codepipeline.types.rule_state._deserialize_cbor(item))
    return out
