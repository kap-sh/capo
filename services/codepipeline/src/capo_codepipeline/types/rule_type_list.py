"""Generated from Smithy shape ``com.amazonaws.codepipeline#RuleTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codepipeline.types.rule_type

RuleTypeList: TypeAlias = list["capo_codepipeline.types.rule_type.RuleType"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RuleTypeList:
    import capo_codepipeline.types.rule_type

    out: RuleTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codepipeline.types.rule_type._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RuleTypeList:
    import capo_codepipeline.types.rule_type

    out: RuleTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codepipeline.types.rule_type._deserialize_cbor(item))
    return out
