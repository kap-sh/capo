"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#ListBusinessPlanItemsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.business_plan_identifier
    import capo_partnercentral_account.types.business_plan_item_id
    import capo_partnercentral_account.types.business_plan_item_status
    import capo_partnercentral_account.types.business_plan_item_type
    import capo_partnercentral_account.types.business_plan_location
    import capo_partnercentral_account.types.catalog
    import capo_partnercentral_account.types.max_results
    import capo_partnercentral_account.types.next_token


class ListBusinessPlanItemsRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_account.types.catalog.Catalog"
    """<p>The catalog to list items in. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>"""
    max_results: NotRequired["capo_partnercentral_account.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in one page. The default is 25.</p>"""
    next_token: NotRequired["capo_partnercentral_account.types.next_token.NextToken"]
    """<p>The token for the next page of results, from a previous response.</p>"""
    plan_identifier: NotRequired[
        "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier"
    ]
    """<p>The business plan, to list only that plan's items. If you don't provide it, the operation lists the items of all your plans in the catalog. Required when you use <code>ContributionByItemId</code> or <code>ContributionToItemId</code>. Specify one of the following:</p> <ul> <li> <p>The plan ID, for example <code>bp-a1b2c3d4e5f6g</code>.</p> </li> <li> <p>The plan's Amazon Resource Name (ARN). Its catalog must match <code>Catalog</code>.</p> </li> </ul>"""
    type: NotRequired[
        "capo_partnercentral_account.types.business_plan_item_type.BusinessPlanItemType"
    ]
    """<p>Lists only items of this type.</p>"""
    status: NotRequired[
        "capo_partnercentral_account.types.business_plan_item_status.BusinessPlanItemStatus"
    ]
    """<p>Lists only items with this status.</p>"""
    location: NotRequired[
        "capo_partnercentral_account.types.business_plan_location.BusinessPlanLocation"
    ]
    """<p>Lists only items with exactly this location. A geographic region such as <code>NORTH_AMERICA</code> doesn't match items whose location is a sub-region or country in that region.</p>"""
    parent_item_id: NotRequired[
        "capo_partnercentral_account.types.business_plan_item_id.BusinessPlanItemId"
    ]
    """<p>The ID of an initiative, to list its activities.</p>"""
    contribution_by_item_id: NotRequired[
        "capo_partnercentral_account.types.business_plan_item_id.BusinessPlanItemId"
    ]
    """<p>The ID of an initiative or activity, to list the goals and key performance indicators (KPIs) that it contributes to. The results list the most recent contribution link first. Requires <code>PlanIdentifier</code>. You can't use it with <code>ContributionToItemId</code>.</p>"""
    contribution_to_item_id: NotRequired[
        "capo_partnercentral_account.types.business_plan_item_id.BusinessPlanItemId"
    ]
    """<p>The ID of a goal or key performance indicator (KPI), to list the initiatives and activities that contribute to it. The results list the most recent contribution link first. Requires <code>PlanIdentifier</code>. You can't use it with <code>ContributionByItemId</code>.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListBusinessPlanItemsRequest) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "plan_identifier" in value:
        out["PlanIdentifier"] = value["plan_identifier"]
    if "type" in value:
        import capo_partnercentral_account.types.business_plan_item_type

        out["Type"] = (
            capo_partnercentral_account.types.business_plan_item_type._serialize_aws_json_1_0(
                value["type"]
            )
        )
    if "status" in value:
        import capo_partnercentral_account.types.business_plan_item_status

        out["Status"] = (
            capo_partnercentral_account.types.business_plan_item_status._serialize_aws_json_1_0(
                value["status"]
            )
        )
    if "location" in value:
        import capo_partnercentral_account.types.business_plan_location

        out["Location"] = (
            capo_partnercentral_account.types.business_plan_location._serialize_aws_json_1_0(
                value["location"]
            )
        )
    if "parent_item_id" in value:
        out["ParentItemId"] = value["parent_item_id"]
    if "contribution_by_item_id" in value:
        out["ContributionByItemId"] = value["contribution_by_item_id"]
    if "contribution_to_item_id" in value:
        out["ContributionToItemId"] = value["contribution_to_item_id"]
    return out
