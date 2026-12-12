"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#ListBusinessPlanItemsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.business_plan_item_summary_list
    import capo_partnercentral_account.types.next_token


class ListBusinessPlanItemsResponse(TypedDict, closed=True):
    business_plan_item_summary_list: "capo_partnercentral_account.types.business_plan_item_summary_list.BusinessPlanItemSummaryList"
    """<p>The items on this page.</p>"""
    next_token: NotRequired["capo_partnercentral_account.types.next_token.NextToken"]
    """<p>The token for the next page of results. A page can contain fewer results than <code>MaxResults</code>, or none, while more results remain. The response doesn't include this field when there are no more results.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ListBusinessPlanItemsResponse) -> dict:
    out: dict = {}
    import capo_partnercentral_account.types.business_plan_item_summary_list

    out["BusinessPlanItemSummaryList"] = (
        capo_partnercentral_account.types.business_plan_item_summary_list.serialize_aws_json_1_0(
            value["business_plan_item_summary_list"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_0(data: dict) -> ListBusinessPlanItemsResponse:
    out: ListBusinessPlanItemsResponse = {}  # type: ignore[typeddict-item]
    if data.get("BusinessPlanItemSummaryList") is not None:
        import capo_partnercentral_account.types.business_plan_item_summary_list

        out["business_plan_item_summary_list"] = (
            capo_partnercentral_account.types.business_plan_item_summary_list.deserialize_aws_json_1_0(
                data["BusinessPlanItemSummaryList"]
            )
        )
    else:
        out["business_plan_item_summary_list"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def redact_sensitive(value: ListBusinessPlanItemsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "business_plan_item_summary_list" in value:
        import capo_partnercentral_account.types.business_plan_item_summary_list

        out["business_plan_item_summary_list"] = (
            capo_partnercentral_account.types.business_plan_item_summary_list.redact_sensitive(
                value["business_plan_item_summary_list"]
            )
        )
    return out
