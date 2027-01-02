"""Generated from Smithy shape ``com.amazonaws.glue#IntegrationResourcePropertyFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.integration_resource_property_filter

IntegrationResourcePropertyFilterList: TypeAlias = list[
    "capo_glue.types.integration_resource_property_filter.IntegrationResourcePropertyFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: IntegrationResourcePropertyFilterList) -> list:
    import capo_glue.types.integration_resource_property_filter

    out: list = []
    for item in value:
        out.append(
            capo_glue.types.integration_resource_property_filter._serialize_aws_json_1_1(
                item
            )
        )
    return out
