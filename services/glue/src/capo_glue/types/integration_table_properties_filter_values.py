"""Generated from Smithy shape ``com.amazonaws.glue#IntegrationTablePropertiesFilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.string128

IntegrationTablePropertiesFilterValues: TypeAlias = list[
    "capo_glue.types.string128.String128"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: IntegrationTablePropertiesFilterValues) -> list:
    return list(value)
