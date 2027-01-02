"""Generated from Smithy shape ``com.amazonaws.costandusagereportservice#ModifyReportDefinitionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cost_and_usage_report_service.types.report_definition
    import capo_cost_and_usage_report_service.types.report_name


class ModifyReportDefinitionRequest(TypedDict, closed=True):
    report_name: "capo_cost_and_usage_report_service.types.report_name.ReportName"
    report_definition: (
        "capo_cost_and_usage_report_service.types.report_definition.ReportDefinition"
    )


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModifyReportDefinitionRequest) -> dict:
    out: dict = {}
    out["ReportName"] = value["report_name"]
    import capo_cost_and_usage_report_service.types.report_definition

    out["ReportDefinition"] = (
        capo_cost_and_usage_report_service.types.report_definition._serialize_aws_json_1_1(
            value["report_definition"]
        )
    )
    return out
