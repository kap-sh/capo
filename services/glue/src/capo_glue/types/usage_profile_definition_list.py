"""Generated from Smithy shape ``com.amazonaws.glue#UsageProfileDefinitionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.usage_profile_definition

UsageProfileDefinitionList: TypeAlias = list[
    "capo_glue.types.usage_profile_definition.UsageProfileDefinition"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UsageProfileDefinitionList:
    import capo_glue.types.usage_profile_definition

    out: UsageProfileDefinitionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_glue.types.usage_profile_definition._deserialize_aws_json_1_1(item)
        )
    return out
