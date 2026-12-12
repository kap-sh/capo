"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#CreateBusinessPlanItemResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.business_plan_arn
    import capo_partnercentral_account.types.business_plan_id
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
    import capo_partnercentral_account.types.completion_status
    import capo_partnercentral_account.types.date_time


class CreateBusinessPlanItemResponse(TypedDict, closed=True):
    plan_id: "capo_partnercentral_account.types.business_plan_id.BusinessPlanId"
    """<p>The ID of the business plan that contains the item.</p>"""
    plan_arn: "capo_partnercentral_account.types.business_plan_arn.BusinessPlanArn"
    """<p>The Amazon Resource Name (ARN) of the business plan that contains the item. Items don't have ARNs.</p>"""
    plan_item_id: (
        "capo_partnercentral_account.types.business_plan_item_id.BusinessPlanItemId"
    )
    """<p>The ID of the item.</p>"""
    catalog: "capo_partnercentral_account.types.catalog.Catalog"
    """<p>The catalog of the business plan: <code>AWS</code> for production or <code>Sandbox</code> for testing.</p>"""
    type: (
        "capo_partnercentral_account.types.business_plan_item_type.BusinessPlanItemType"
    )
    """<p>The type of the item. An item has one of the following types:</p> <ul> <li> <p> <code>GOAL</code> - A revenue objective for the plan year, with a target.</p> </li> <li> <p> <code>KPI</code> - A key performance indicator (KPI) that measures one of the predefined business plan metrics.</p> </li> <li> <p> <code>INITIATIVE</code> - A program that you run during the plan year.</p> </li> <li> <p> <code>ACTIVITY</code> - A task in an initiative.</p> </li> <li> <p> <code>PARTNERSHIP_GOAL</code> - A partnership goal from a business plan that AWS migrated to AWS Partner Central. You can't create items of this type.</p> </li> <li> <p> <code>STRATEGIC_GOAL</code> - A strategic goal from a business plan that AWS migrated to AWS Partner Central. You can't create items of this type.</p> </li> </ul>"""
    name: NotRequired[
        "capo_partnercentral_account.types.business_plan_item_name.BusinessPlanItemName"
    ]
    owner: NotRequired[
        "capo_partnercentral_account.types.business_plan_item_owner.BusinessPlanItemOwner"
    ]
    """<p>The person in your organization who owns the item. The response doesn't include this field if the item has no owner.</p>"""
    status: "capo_partnercentral_account.types.business_plan_item_status.BusinessPlanItemStatus"
    """<p>The progress status of the item. An item has one of the following statuses:</p> <ul> <li> <p> <code>NOT_STARTED</code> - Work on the item hasn't started.</p> </li> <li> <p> <code>ON_TRACK</code> - The item is on track.</p> </li> <li> <p> <code>AT_RISK</code> - The item is at risk.</p> </li> <li> <p> <code>DROPPED</code> - You stopped working on the item. You can change the status again later.</p> </li> <li> <p> <code>COMPLETED</code> - The item is complete.</p> </li> <li> <p> <code>MISSED</code> - The item didn't meet its target. Applies only to <code>GOAL</code>, <code>KPI</code>, <code>PARTNERSHIP_GOAL</code>, and <code>STRATEGIC_GOAL</code> items.</p> </li> <li> <p> <code>NOT_COMPLETE</code> - The item wasn't completed. Applies only to <code>INITIATIVE</code> and <code>ACTIVITY</code> items.</p> </li> </ul> <p>You set <code>Status</code>. For goals and key performance indicators (KPIs), AWS Partner Central also reports whether the item met its target in <code>CompletionStatus</code>.</p>"""
    completion_status: NotRequired[
        "capo_partnercentral_account.types.completion_status.CompletionStatus"
    ]
    """<p>Indicates whether a goal or key performance indicator (KPI) met its target: <code>COMPLETED</code> or <code>DID_NOT_MEET</code>. AWS Partner Central sets this value from the item's results, and you can't change it. The response doesn't include this field for other item types, or until the outcome is known.</p>"""
    stage: NotRequired[
        "capo_partnercentral_account.types.business_plan_item_stage.BusinessPlanItemStage"
    ]
    """<p>The stage that the item belongs to: <code>BUILD</code>, <code>MARKET</code>, <code>SELL</code>, or <code>ONBOARD</code>.</p>"""
    due_at: NotRequired["capo_partnercentral_account.types.date_time.DateTime"]
    """<p>The date and time when the initiative or activity is due, in ISO 8601 format (UTC). The response doesn't include this field for other item types, or if no due date is set.</p>"""
    location: NotRequired[
        "capo_partnercentral_account.types.business_plan_location.BusinessPlanLocation"
    ]
    """<p>The location of the item. If the response doesn't include this field, the item has the plan's location.</p>"""
    parent_item_id: NotRequired[
        "capo_partnercentral_account.types.business_plan_item_id.BusinessPlanItemId"
    ]
    """<p>For an activity, the ID of the initiative that contains it. The response doesn't include this field for other item types.</p>"""
    contributes_to_item_ids: NotRequired[
        "capo_partnercentral_account.types.business_plan_item_id_list.BusinessPlanItemIdList"
    ]
    """<p>For an initiative or activity, the IDs of the goals and key performance indicators (KPIs) that it contributes to. The response doesn't include this field for other item types, or if the item has no contribution links.</p> <p>To get the types and names of these items, call <code>ListBusinessPlanItems</code> with <code>ContributionByItemId</code> set to this item's ID.</p>"""
    keywords: NotRequired[
        "capo_partnercentral_account.types.business_plan_item_keyword_list.BusinessPlanItemKeywordList"
    ]
    """<p>The keywords of the item.</p>"""
    detail: "capo_partnercentral_account.types.business_plan_item_detail.BusinessPlanItemDetail"
    """<p>The content of the item, as a JSON document that follows the plan's item schema. Its structure depends on the item's <code>Type</code> and, for an activity, its <code>Stage</code>.</p>"""
    created_at: "capo_partnercentral_account.types.date_time.DateTime"
    """<p>The date and time when the item was created, in ISO 8601 format (UTC).</p>"""
    updated_at: "capo_partnercentral_account.types.date_time.DateTime"
    """<p>The date and time when the item was last updated, in ISO 8601 format (UTC).</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CreateBusinessPlanItemResponse) -> dict:
    out: dict = {}
    out["PlanId"] = value["plan_id"]
    out["PlanArn"] = value["plan_arn"]
    out["PlanItemId"] = value["plan_item_id"]
    out["Catalog"] = value["catalog"]
    import capo_partnercentral_account.types.business_plan_item_type

    out["Type"] = (
        capo_partnercentral_account.types.business_plan_item_type.serialize_aws_json_1_0(
            value["type"]
        )
    )
    if "name" in value:
        out["Name"] = value["name"]
    if "owner" in value:
        out["Owner"] = value["owner"]
    import capo_partnercentral_account.types.business_plan_item_status

    out["Status"] = (
        capo_partnercentral_account.types.business_plan_item_status.serialize_aws_json_1_0(
            value["status"]
        )
    )
    if "completion_status" in value:
        import capo_partnercentral_account.types.completion_status

        out["CompletionStatus"] = (
            capo_partnercentral_account.types.completion_status.serialize_aws_json_1_0(
                value["completion_status"]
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
    if "location" in value:
        import capo_partnercentral_account.types.business_plan_location

        out["Location"] = (
            capo_partnercentral_account.types.business_plan_location.serialize_aws_json_1_0(
                value["location"]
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
    import capo_partnercentral_account.types.date_time

    out["CreatedAt"] = (
        capo_partnercentral_account.types.date_time.serialize_aws_json_1_0(
            value["created_at"]
        )
    )
    import capo_partnercentral_account.types.date_time

    out["UpdatedAt"] = (
        capo_partnercentral_account.types.date_time.serialize_aws_json_1_0(
            value["updated_at"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> CreateBusinessPlanItemResponse:
    out: CreateBusinessPlanItemResponse = {}  # type: ignore[typeddict-item]
    if data.get("PlanId") is not None:
        out["plan_id"] = data["PlanId"]
    else:
        out["plan_id"] = ""
    if data.get("PlanArn") is not None:
        out["plan_arn"] = data["PlanArn"]
    else:
        out["plan_arn"] = ""
    if data.get("PlanItemId") is not None:
        out["plan_item_id"] = data["PlanItemId"]
    else:
        out["plan_item_id"] = ""
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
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
    if data.get("Owner") is not None:
        out["owner"] = data["Owner"]
    if data.get("Status") is not None:
        import capo_partnercentral_account.types.business_plan_item_status

        out["status"] = (
            capo_partnercentral_account.types.business_plan_item_status.deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_partnercentral_account.types.business_plan_item_status.BusinessPlanItemStatus",
            "",
        )
    if data.get("CompletionStatus") is not None:
        import capo_partnercentral_account.types.completion_status

        out["completion_status"] = (
            capo_partnercentral_account.types.completion_status.deserialize_aws_json_1_0(
                data["CompletionStatus"]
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
    if data.get("Location") is not None:
        import capo_partnercentral_account.types.business_plan_location

        out["location"] = (
            capo_partnercentral_account.types.business_plan_location.deserialize_aws_json_1_0(
                data["Location"]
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
    if data.get("CreatedAt") is not None:
        import capo_partnercentral_account.types.date_time

        out["created_at"] = (
            capo_partnercentral_account.types.date_time.deserialize_aws_json_1_0(
                data["CreatedAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("UpdatedAt") is not None:
        import capo_partnercentral_account.types.date_time

        out["updated_at"] = (
            capo_partnercentral_account.types.date_time.deserialize_aws_json_1_0(
                data["UpdatedAt"]
            )
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out


def redact_sensitive(value: CreateBusinessPlanItemResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "owner" in value:
        out["owner"] = "*** Sensitive Data Redacted ***"
    if "detail" in value:
        out["detail"] = "*** Sensitive Data Redacted ***"
    return out
