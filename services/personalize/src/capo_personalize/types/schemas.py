"""Generated from Smithy shape ``com.amazonaws.personalize#Schemas``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_personalize.types.dataset_schema_summary

Schemas: TypeAlias = list[
    "capo_personalize.types.dataset_schema_summary.DatasetSchemaSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Schemas:
    import capo_personalize.types.dataset_schema_summary

    out: Schemas = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_personalize.types.dataset_schema_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
