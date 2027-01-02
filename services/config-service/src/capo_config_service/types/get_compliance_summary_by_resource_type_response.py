"""Generated from Smithy shape ``com.amazonaws.configservice#GetComplianceSummaryByResourceTypeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.compliance_summaries_by_resource_type


class GetComplianceSummaryByResourceTypeResponse(TypedDict, closed=True):
    compliance_summaries_by_resource_type: NotRequired[
        "capo_config_service.types.compliance_summaries_by_resource_type.ComplianceSummariesByResourceType"
    ]
    """<p>The number of resources that are compliant and the number that are noncompliant. If one or more resource types were provided with the request, the numbers are returned for each resource type. The maximum number returned is 100.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetComplianceSummaryByResourceTypeResponse:
    out: GetComplianceSummaryByResourceTypeResponse = {}  # type: ignore[typeddict-item]
    if data.get("ComplianceSummariesByResourceType") is not None:
        import capo_config_service.types.compliance_summaries_by_resource_type

        out["compliance_summaries_by_resource_type"] = (
            capo_config_service.types.compliance_summaries_by_resource_type._deserialize_aws_json_1_1(
                data["ComplianceSummariesByResourceType"]
            )
        )
    return out
