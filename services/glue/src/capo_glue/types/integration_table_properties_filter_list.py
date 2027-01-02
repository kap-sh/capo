"""Generated from Smithy shape ``com.amazonaws.glue#IntegrationTablePropertiesFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.integration_table_properties_filter

IntegrationTablePropertiesFilterList: TypeAlias = list[
    "capo_glue.types.integration_table_properties_filter.IntegrationTablePropertiesFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: IntegrationTablePropertiesFilterList) -> list:
    import capo_glue.types.integration_table_properties_filter

    out: list = []
    for item in value:
        out.append(
            capo_glue.types.integration_table_properties_filter._serialize_aws_json_1_1(
                item
            )
        )
    return out
