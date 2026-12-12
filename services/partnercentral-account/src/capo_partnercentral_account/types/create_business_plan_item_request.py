"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#CreateBusinessPlanItemRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.business_plan_identifier
    import capo_partnercentral_account.types.business_plan_item_detail
    import capo_partnercentral_account.types.business_plan_item_id
    import capo_partnercentral_account.types.business_plan_item_id_list
    import capo_partnercentral_account.types.business_plan_item_keyword_list
    import capo_partnercentral_account.types.business_plan_item_name
    import capo_partnercentral_account.types.business_plan_item_owner
    import capo_partnercentral_account.types.business_plan_item_stage
    import capo_partnercentral_account.types.business_plan_item_status
    import capo_partnercentral_account.types.business_plan_item_type
    import capo_partnercentral_account.types.business_plan_location
    import capo_partnercentral_account.types.catalog
    import capo_partnercentral_account.types.client_token
    import capo_partnercentral_account.types.date_time


class CreateBusinessPlanItemRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_account.types.catalog.Catalog"
    """<p>The catalog of the business plan. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>"""
    plan_identifier: "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier"
    """<p>The business plan. Specify one of the following:</p> <ul> <li> <p>The plan ID, for example <code>bp-a1b2c3d4e5f6g</code>.</p> </li> <li> <p>The plan's Amazon Resource Name (ARN). Its catalog must match <code>Catalog</code>.</p> </li> </ul>"""
    type: (
        "capo_partnercentral_account.types.business_plan_item_type.BusinessPlanItemType"
    )
    """<p>The type of the item. You can create items of the following types:</p> <ul> <li> <p> <code>GOAL</code> - A revenue objective for the plan year, with a target.</p> </li> <li> <p> <code>KPI</code> - A key performance indicator (KPI) that measures one of the predefined business plan metrics.</p> </li> <li> <p> <code>INITIATIVE</code> - A program that you run during the plan year.</p> </li> <li> <p> <code>ACTIVITY</code> - A task in an initiative.</p> </li> </ul> <p>You can't create <code>PARTNERSHIP_GOAL</code> or <code>STRATEGIC_GOAL</code> items.</p>"""
    name: (
        "capo_partnercentral_account.types.business_plan_item_name.BusinessPlanItemName"
    )
    """<p>The name that you give the item. Required when you create or update an item of any type. When you update an item, the name that you provide replaces the current name.</p>"""
    status: NotRequired[
        "capo_partnercentral_account.types.business_plan_item_status.BusinessPlanItemStatus"
    ]
    """<p>The progress status of the item. If you don't provide a status when you create an item, the status is <code>NOT_STARTED</code>. You can use the following statuses:</p> <ul> <li> <p> <code>NOT_STARTED</code> - Work on the item hasn't started.</p> </li> <li> <p> <code>ON_TRACK</code> - The item is on track.</p> </li> <li> <p> <code>AT_RISK</code> - The item is at risk.</p> </li> <li> <p> <code>DROPPED</code> - You stopped working on the item. You can change the status again later.</p> </li> <li> <p> <code>COMPLETED</code> - The item is complete.</p> </li> <li> <p> <code>MISSED</code> - The item didn't meet its target. Applies only to <code>GOAL</code>, <code>KPI</code>, <code>PARTNERSHIP_GOAL</code>, and <code>STRATEGIC_GOAL</code> items.</p> </li> <li> <p> <code>NOT_COMPLETE</code> - The item wasn't completed. Applies only to <code>INITIATIVE</code> and <code>ACTIVITY</code> items.</p> </li> </ul>"""
    owner: NotRequired[
        "capo_partnercentral_account.types.business_plan_item_owner.BusinessPlanItemOwner"
    ]
    """<p>The person in your organization who owns the item. If you don't provide an owner when you create an item, the item has no owner. When you update an item, the owner doesn't change if you don't provide one.</p>"""
    location: NotRequired[
        "capo_partnercentral_account.types.business_plan_location.BusinessPlanLocation"
    ]
    """<p>The location of the item. Locations have four levels: <code>GLOBAL</code>, a geographic region such as <code>NORTH_AMERICA</code>, a sub-region such as <code>CANADA_SUB_REGION</code>, and a country, as an ISO 3166-1 alpha-2 code such as <code>CA</code>. Each level contains the levels below it. The item's location must be the same as, or within, the location of the plan and of the item's parent initiative. For example, in a plan whose location is <code>NORTH_AMERICA</code>, an item can use <code>NORTH_AMERICA</code>, <code>CANADA_SUB_REGION</code>, or <code>CA</code>, but not <code>GLOBAL</code> or <code>EUROPE_NORTH</code>. If you don't provide a location when you create an item, the item has the plan's location.</p>"""
    stage: NotRequired[
        "capo_partnercentral_account.types.business_plan_item_stage.BusinessPlanItemStage"
    ]
    """<p>The stage that the item belongs to: <code>BUILD</code>, <code>MARKET</code>, <code>SELL</code>, or <code>ONBOARD</code>. If an activity's stage is <code>MARKET</code>, its <code>Detail</code> must follow the <code>MARKETING_ACTIVITY</code> entry of the plan's item schema.</p>"""
    due_at: NotRequired["capo_partnercentral_account.types.date_time.DateTime"]
    """<p>The date and time when the item is due, in ISO 8601 format (UTC). Applies only to initiatives and activities. After you set a due date, you can change it but not remove it.</p>"""
    parent_item_id: NotRequired[
        "capo_partnercentral_account.types.business_plan_item_id.BusinessPlanItemId"
    ]
    """<p>The ID of the initiative that contains the activity. The initiative must be in the same plan. Required for activities and not allowed for other item types.</p>"""
    contributes_to_item_ids: NotRequired[
        "capo_partnercentral_account.types.business_plan_item_id_list.BusinessPlanItemIdList"
    ]
    """<p>The IDs of the goals and key performance indicators (KPIs) in the same plan that the item contributes to. Applies only to initiatives and activities. You can list up to 10 goals and 10 KPIs.</p> <p>When you update an item, the list that you provide replaces the current list, and an empty list removes all contribution links. If you send two updates to the same item at the same time, the update that AWS Partner Central processes last takes effect.</p>"""
    keywords: NotRequired[
        "capo_partnercentral_account.types.business_plan_item_keyword_list.BusinessPlanItemKeywordList"
    ]
    """<p>Keywords for the item, up to 20. When you update an item, the list that you provide replaces the current list, and an empty list removes all keywords.</p>"""
    detail: "capo_partnercentral_account.types.business_plan_item_detail.BusinessPlanItemDetail"
    """<p>The content of the item, as a JSON document that follows the plan's item schema. Its structure depends on the item's <code>Type</code> and, for an activity, its <code>Stage</code>. To get the schema, call <code>GetBusinessPlanItemSchema</code>.</p>"""
    client_token: NotRequired[
        "capo_partnercentral_account.types.client_token.ClientToken"
    ]
    """<p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same token and the same parameters, the operation doesn't make the change again and returns the result of the first request. If you use the same token with different parameters, the operation returns a <code>ConflictException</code>. If you use an AWS SDK and don't provide a token, the SDK generates one.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CreateBusinessPlanItemRequest) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    out["PlanIdentifier"] = value["plan_identifier"]
    import capo_partnercentral_account.types.business_plan_item_type

    out["Type"] = (
        capo_partnercentral_account.types.business_plan_item_type.serialize_aws_json_1_0(
            value["type"]
        )
    )
    out["Name"] = value["name"]
    if "status" in value:
        import capo_partnercentral_account.types.business_plan_item_status

        out["Status"] = (
            capo_partnercentral_account.types.business_plan_item_status.serialize_aws_json_1_0(
                value["status"]
            )
        )
    if "owner" in value:
        out["Owner"] = value["owner"]
    if "location" in value:
        import capo_partnercentral_account.types.business_plan_location

        out["Location"] = (
            capo_partnercentral_account.types.business_plan_location.serialize_aws_json_1_0(
                value["location"]
            )
        )
    if "stage" in value:
        import capo_partnercentral_account.types.business_plan_item_stage

        out["Stage"] = (
            capo_partnercentral_account.types.business_plan_item_stage.serialize_aws_json_1_0(
                value["stage"]
            )
        )
    if "due_at" in value:
        import capo_partnercentral_account.types.date_time

        out["DueAt"] = (
            capo_partnercentral_account.types.date_time.serialize_aws_json_1_0(
                value["due_at"]
            )
        )
    if "parent_item_id" in value:
        out["ParentItemId"] = value["parent_item_id"]
    if "contributes_to_item_ids" in value:
        import capo_partnercentral_account.types.business_plan_item_id_list

        out["ContributesToItemIds"] = (
            capo_partnercentral_account.types.business_plan_item_id_list.serialize_aws_json_1_0(
                value["contributes_to_item_ids"]
            )
        )
    if "keywords" in value:
        import capo_partnercentral_account.types.business_plan_item_keyword_list

        out["Keywords"] = (
            capo_partnercentral_account.types.business_plan_item_keyword_list.serialize_aws_json_1_0(
                value["keywords"]
            )
        )
    out["Detail"] = value["detail"]
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    return out


def deserialize_aws_json_1_0(data: dict) -> CreateBusinessPlanItemRequest:
    out: CreateBusinessPlanItemRequest = {}  # type: ignore[typeddict-item]
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
    if data.get("PlanIdentifier") is not None:
        out["plan_identifier"] = data["PlanIdentifier"]
    else:
        out["plan_identifier"] = ""
    if data.get("Type") is not None:
        import capo_partnercentral_account.types.business_plan_item_type

        out["type"] = (
            capo_partnercentral_account.types.business_plan_item_type.deserialize_aws_json_1_0(
                data["Type"]
            )
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_partnercentral_account.types.business_plan_item_type.BusinessPlanItemType",
            "",
        )
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Status") is not None:
        import capo_partnercentral_account.types.business_plan_item_status

        out["status"] = (
            capo_partnercentral_account.types.business_plan_item_status.deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    if data.get("Owner") is not None:
        out["owner"] = data["Owner"]
    if data.get("Location") is not None:
        import capo_partnercentral_account.types.business_plan_location

        out["location"] = (
            capo_partnercentral_account.types.business_plan_location.deserialize_aws_json_1_0(
                data["Location"]
            )
        )
    if data.get("Stage") is not None:
        import capo_partnercentral_account.types.business_plan_item_stage

        out["stage"] = (
            capo_partnercentral_account.types.business_plan_item_stage.deserialize_aws_json_1_0(
                data["Stage"]
            )
        )
    if data.get("DueAt") is not None:
        import capo_partnercentral_account.types.date_time

        out["due_at"] = (
            capo_partnercentral_account.types.date_time.deserialize_aws_json_1_0(
                data["DueAt"]
            )
        )
    if data.get("ParentItemId") is not None:
        out["parent_item_id"] = data["ParentItemId"]
    if data.get("ContributesToItemIds") is not None:
        import capo_partnercentral_account.types.business_plan_item_id_list

        out["contributes_to_item_ids"] = (
            capo_partnercentral_account.types.business_plan_item_id_list.deserialize_aws_json_1_0(
                data["ContributesToItemIds"]
            )
        )
    if data.get("Keywords") is not None:
        import capo_partnercentral_account.types.business_plan_item_keyword_list

        out["keywords"] = (
            capo_partnercentral_account.types.business_plan_item_keyword_list.deserialize_aws_json_1_0(
                data["Keywords"]
            )
        )
    if data.get("Detail") is not None:
        out["detail"] = data["Detail"]
    else:
        out["detail"] = None
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    return out


def redact_sensitive(value: CreateBusinessPlanItemRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "owner" in value:
        out["owner"] = "*** Sensitive Data Redacted ***"
    if "detail" in value:
        out["detail"] = "*** Sensitive Data Redacted ***"
    return out
