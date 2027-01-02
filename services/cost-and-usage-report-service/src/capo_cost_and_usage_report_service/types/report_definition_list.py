"""Generated from Smithy shape ``com.amazonaws.costandusagereportservice#ReportDefinitionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_and_usage_report_service.types.report_definition

ReportDefinitionList: TypeAlias = list[
    "capo_cost_and_usage_report_service.types.report_definition.ReportDefinition"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ReportDefinitionList:
    import capo_cost_and_usage_report_service.types.report_definition

    out: ReportDefinitionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_and_usage_report_service.types.report_definition._deserialize_aws_json_1_1(
                item
            )
        )
    return out
