"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#ListBusinessPlansResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.business_plan_summary_list
    import capo_partnercentral_account.types.next_token


class ListBusinessPlansResponse(TypedDict, closed=True):
    business_plan_summary_list: "capo_partnercentral_account.types.business_plan_summary_list.BusinessPlanSummaryList"
    """<p>The business plans on this page, most recently updated first.</p>"""
    next_token: NotRequired["capo_partnercentral_account.types.next_token.NextToken"]
    """<p>The token for the next page of results. A page can contain fewer results than <code>MaxResults</code>, or none, while more results remain. The response doesn't include this field when there are no more results.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListBusinessPlansResponse:
    out: ListBusinessPlansResponse = {}  # type: ignore[typeddict-item]
    if data.get("BusinessPlanSummaryList") is not None:
        import capo_partnercentral_account.types.business_plan_summary_list

        out["business_plan_summary_list"] = (
            capo_partnercentral_account.types.business_plan_summary_list._deserialize_aws_json_1_0(
                data["BusinessPlanSummaryList"]
            )
        )
    else:
        out["business_plan_summary_list"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
