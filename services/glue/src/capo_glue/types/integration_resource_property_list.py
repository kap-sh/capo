"""Generated from Smithy shape ``com.amazonaws.glue#IntegrationResourcePropertyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.integration_resource_property

IntegrationResourcePropertyList: TypeAlias = list[
    "capo_glue.types.integration_resource_property.IntegrationResourceProperty"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> IntegrationResourcePropertyList:
    import capo_glue.types.integration_resource_property

    out: IntegrationResourcePropertyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_glue.types.integration_resource_property._deserialize_aws_json_1_1(
                item
            )
        )
    return out
