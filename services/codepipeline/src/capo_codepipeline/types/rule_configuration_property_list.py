"""Generated from Smithy shape ``com.amazonaws.codepipeline#RuleConfigurationPropertyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codepipeline.types.rule_configuration_property

RuleConfigurationPropertyList: TypeAlias = list[
    "capo_codepipeline.types.rule_configuration_property.RuleConfigurationProperty"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RuleConfigurationPropertyList:
    import capo_codepipeline.types.rule_configuration_property

    out: RuleConfigurationPropertyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codepipeline.types.rule_configuration_property._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RuleConfigurationPropertyList:
    import capo_codepipeline.types.rule_configuration_property

    out: RuleConfigurationPropertyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codepipeline.types.rule_configuration_property._deserialize_cbor(item)
        )
    return out
