"""Generated from Smithy shape ``com.amazonaws.ssm#ListResourceComplianceSummariesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.next_token
    import capo_ssm.types.resource_compliance_summary_item_list


class ListResourceComplianceSummariesResult(TypedDict, closed=True):
    resource_compliance_summary_items: NotRequired[
        "capo_ssm.types.resource_compliance_summary_item_list.ResourceComplianceSummaryItemList"
    ]
    """<p>A summary count for specified or targeted managed nodes. Summary count includes information about compliant and non-compliant State Manager associations, patch status, or custom items according to the filter criteria that you specify. </p>"""
    next_token: NotRequired["capo_ssm.types.next_token.NextToken"]
    """<p>The token for the next set of items to return. Use this token to get the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListResourceComplianceSummariesResult:
    out: ListResourceComplianceSummariesResult = {}  # type: ignore[typeddict-item]
    if data.get("ResourceComplianceSummaryItems") is not None:
        import capo_ssm.types.resource_compliance_summary_item_list

        out["resource_compliance_summary_items"] = (
            capo_ssm.types.resource_compliance_summary_item_list._deserialize_aws_json_1_1(
                data["ResourceComplianceSummaryItems"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
