"""Generated from Smithy shape ``com.amazonaws.ssm#ListComplianceSummariesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.compliance_summary_item_list
    import capo_ssm.types.next_token


class ListComplianceSummariesResult(TypedDict, closed=True):
    compliance_summary_items: NotRequired[
        "capo_ssm.types.compliance_summary_item_list.ComplianceSummaryItemList"
    ]
    """<p>A list of compliant and non-compliant summary counts based on compliance types. For example, this call returns State Manager associations, patches, or custom compliance types according to the filter criteria that you specified.</p>"""
    next_token: NotRequired["capo_ssm.types.next_token.NextToken"]
    """<p>The token for the next set of items to return. Use this token to get the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListComplianceSummariesResult:
    out: ListComplianceSummariesResult = {}  # type: ignore[typeddict-item]
    if data.get("ComplianceSummaryItems") is not None:
        import capo_ssm.types.compliance_summary_item_list

        out["compliance_summary_items"] = (
            capo_ssm.types.compliance_summary_item_list._deserialize_aws_json_1_1(
                data["ComplianceSummaryItems"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
