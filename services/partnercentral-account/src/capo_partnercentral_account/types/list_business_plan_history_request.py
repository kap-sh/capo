"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#ListBusinessPlanHistoryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.business_plan_history_scope
    import capo_partnercentral_account.types.business_plan_identifier
    import capo_partnercentral_account.types.business_plan_item_id
    import capo_partnercentral_account.types.business_plan_item_type
    import capo_partnercentral_account.types.catalog
    import capo_partnercentral_account.types.max_results
    import capo_partnercentral_account.types.next_token


class ListBusinessPlanHistoryRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_account.types.catalog.Catalog"
    """<p>The catalog of the business plan. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>"""
    plan_identifier: "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier"
    """<p>The business plan. Specify one of the following:</p> <ul> <li> <p>The plan ID, for example <code>bp-a1b2c3d4e5f6g</code>.</p> </li> <li> <p>The plan's Amazon Resource Name (ARN). Its catalog must match <code>Catalog</code>.</p> </li> </ul>"""
    max_results: NotRequired["capo_partnercentral_account.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in one page. The default is 25.</p>"""
    next_token: NotRequired["capo_partnercentral_account.types.next_token.NextToken"]
    """<p>The token for the next page of results, from a previous response.</p>"""
    scope: NotRequired[
        "capo_partnercentral_account.types.business_plan_history_scope.BusinessPlanHistoryScope"
    ]
    """<p>Lists only changes to the plan (<code>PLAN</code>) or only changes to its items (<code>ITEM</code>). You can't use <code>PLAN</code> with <code>PlanItemId</code> or <code>Type</code>.</p>"""
    plan_item_id: NotRequired[
        "capo_partnercentral_account.types.business_plan_item_id.BusinessPlanItemId"
    ]
    """<p>The ID of an item, to list only the changes to that item. The history of a deleted item remains available.</p>"""
    type: NotRequired[
        "capo_partnercentral_account.types.business_plan_item_type.BusinessPlanItemType"
    ]
    """<p>An item type, to list only the changes to items of that type.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ListBusinessPlanHistoryRequest) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    out["PlanIdentifier"] = value["plan_identifier"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "scope" in value:
        import capo_partnercentral_account.types.business_plan_history_scope

        out["Scope"] = (
            capo_partnercentral_account.types.business_plan_history_scope.serialize_aws_json_1_0(
                value["scope"]
            )
        )
    if "plan_item_id" in value:
        out["PlanItemId"] = value["plan_item_id"]
    if "type" in value:
        import capo_partnercentral_account.types.business_plan_item_type

        out["Type"] = (
            capo_partnercentral_account.types.business_plan_item_type.serialize_aws_json_1_0(
                value["type"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> ListBusinessPlanHistoryRequest:
    out: ListBusinessPlanHistoryRequest = {}  # type: ignore[typeddict-item]
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
    if data.get("PlanIdentifier") is not None:
        out["plan_identifier"] = data["PlanIdentifier"]
    else:
        out["plan_identifier"] = ""
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Scope") is not None:
        import capo_partnercentral_account.types.business_plan_history_scope

        out["scope"] = (
            capo_partnercentral_account.types.business_plan_history_scope.deserialize_aws_json_1_0(
                data["Scope"]
            )
        )
    if data.get("PlanItemId") is not None:
        out["plan_item_id"] = data["PlanItemId"]
    if data.get("Type") is not None:
        import capo_partnercentral_account.types.business_plan_item_type

        out["type"] = (
            capo_partnercentral_account.types.business_plan_item_type.deserialize_aws_json_1_0(
                data["Type"]
            )
        )
    return out
