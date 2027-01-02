"""Generated from Smithy shape ``com.amazonaws.costandusagereportservice#SchemaElementList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_and_usage_report_service.types.schema_element

SchemaElementList: TypeAlias = list[
    "capo_cost_and_usage_report_service.types.schema_element.SchemaElement"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SchemaElementList) -> list:
    import capo_cost_and_usage_report_service.types.schema_element

    out: list = []
    for item in value:
        out.append(
            capo_cost_and_usage_report_service.types.schema_element._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> SchemaElementList:
    import capo_cost_and_usage_report_service.types.schema_element

    out: SchemaElementList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_and_usage_report_service.types.schema_element._deserialize_aws_json_1_1(
                item
            )
        )
    return out
