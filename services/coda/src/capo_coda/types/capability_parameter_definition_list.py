"""Generated from Smithy shape ``com.amazonaws.coda#CapabilityParameterDefinitionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_coda.types.capability_parameter_definition

CapabilityParameterDefinitionList: TypeAlias = list[
    "capo_coda.types.capability_parameter_definition.CapabilityParameterDefinition"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CapabilityParameterDefinitionList) -> list:
    import capo_coda.types.capability_parameter_definition

    out: list = []
    for item in value:
        out.append(
            capo_coda.types.capability_parameter_definition._serialize_aws_json_1_0(
                item
            )
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> CapabilityParameterDefinitionList:
    import capo_coda.types.capability_parameter_definition

    out: CapabilityParameterDefinitionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_coda.types.capability_parameter_definition._deserialize_aws_json_1_0(
                item
            )
        )
    return out
