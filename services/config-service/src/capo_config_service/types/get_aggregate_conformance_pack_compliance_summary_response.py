"""Generated from Smithy shape ``com.amazonaws.configservice#GetAggregateConformancePackComplianceSummaryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.aggregate_conformance_pack_compliance_summary_list
    import capo_config_service.types.next_token
    import capo_config_service.types.string_with_char_limit256


class GetAggregateConformancePackComplianceSummaryResponse(TypedDict, closed=True):
    aggregate_conformance_pack_compliance_summaries: NotRequired[
        "capo_config_service.types.aggregate_conformance_pack_compliance_summary_list.AggregateConformancePackComplianceSummaryList"
    ]
    """<p>Returns a list of <code>AggregateConformancePackComplianceSummary</code> object.</p>"""
    group_by_key: NotRequired[
        "capo_config_service.types.string_with_char_limit256.StringWithCharLimit256"
    ]
    """<p>Groups the result based on Amazon Web Services account ID or Amazon Web Services Region.</p>"""
    next_token: NotRequired["capo_config_service.types.next_token.NextToken"]
    """<p>The <code>nextToken</code> string returned on a previous page that you use to get the next page of results in a paginated response.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> GetAggregateConformancePackComplianceSummaryResponse:
    out: GetAggregateConformancePackComplianceSummaryResponse = {}  # type: ignore[typeddict-item]
    if data.get("AggregateConformancePackComplianceSummaries") is not None:
        import capo_config_service.types.aggregate_conformance_pack_compliance_summary_list

        out["aggregate_conformance_pack_compliance_summaries"] = (
            capo_config_service.types.aggregate_conformance_pack_compliance_summary_list._deserialize_aws_json_1_1(
                data["AggregateConformancePackComplianceSummaries"]
            )
        )
    if data.get("GroupByKey") is not None:
        out["group_by_key"] = data["GroupByKey"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
