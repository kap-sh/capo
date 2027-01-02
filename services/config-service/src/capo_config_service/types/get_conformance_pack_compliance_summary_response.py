"""Generated from Smithy shape ``com.amazonaws.configservice#GetConformancePackComplianceSummaryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.conformance_pack_compliance_summary_list
    import capo_config_service.types.next_token


class GetConformancePackComplianceSummaryResponse(TypedDict, closed=True):
    conformance_pack_compliance_summary_list: NotRequired[
        "capo_config_service.types.conformance_pack_compliance_summary_list.ConformancePackComplianceSummaryList"
    ]
    """<p>A list of <code>ConformancePackComplianceSummary</code> objects. </p>"""
    next_token: NotRequired["capo_config_service.types.next_token.NextToken"]
    """<p>The nextToken string returned on a previous page that you use to get the next page of results in a paginated response.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> GetConformancePackComplianceSummaryResponse:
    out: GetConformancePackComplianceSummaryResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConformancePackComplianceSummaryList") is not None:
        import capo_config_service.types.conformance_pack_compliance_summary_list

        out["conformance_pack_compliance_summary_list"] = (
            capo_config_service.types.conformance_pack_compliance_summary_list._deserialize_aws_json_1_1(
                data["ConformancePackComplianceSummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
