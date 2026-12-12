"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#BusinessPlanHistoryEntry``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.business_plan_arn
    import capo_partnercentral_account.types.business_plan_history_action
    import capo_partnercentral_account.types.business_plan_history_attribute_change_list
    import capo_partnercentral_account.types.business_plan_history_change_actor
    import capo_partnercentral_account.types.business_plan_history_entry_id
    import capo_partnercentral_account.types.business_plan_history_scope
    import capo_partnercentral_account.types.business_plan_id
    import capo_partnercentral_account.types.business_plan_item_id
    import capo_partnercentral_account.types.business_plan_item_type
    import capo_partnercentral_account.types.catalog
    import capo_partnercentral_account.types.date_time


class BusinessPlanHistoryEntry(TypedDict, closed=True):
    id: "capo_partnercentral_account.types.business_plan_history_entry_id.BusinessPlanHistoryEntryId"
    """<p>The ID of the history entry.</p>"""
    scope: "capo_partnercentral_account.types.business_plan_history_scope.BusinessPlanHistoryScope"
    """<p>Indicates whether the entry records a change to the plan (<code>PLAN</code>) or to one of its items (<code>ITEM</code>).</p>"""
    action: "capo_partnercentral_account.types.business_plan_history_action.BusinessPlanHistoryAction"
    """<p>The kind of change: <code>CREATE</code>, <code>UPDATE</code>, or <code>DELETE</code>.</p>"""
    plan_id: "capo_partnercentral_account.types.business_plan_id.BusinessPlanId"
    """<p>The ID of the business plan.</p>"""
    plan_arn: "capo_partnercentral_account.types.business_plan_arn.BusinessPlanArn"
    """<p>The Amazon Resource Name (ARN) of the business plan.</p>"""
    plan_item_id: NotRequired[
        "capo_partnercentral_account.types.business_plan_item_id.BusinessPlanItemId"
    ]
    """<p>The ID of the item that changed. The response includes this field only when <code>Scope</code> is <code>ITEM</code>.</p>"""
    catalog: "capo_partnercentral_account.types.catalog.Catalog"
    """<p>The catalog of the business plan: <code>AWS</code> for production or <code>Sandbox</code> for testing.</p>"""
    type: NotRequired[
        "capo_partnercentral_account.types.business_plan_item_type.BusinessPlanItemType"
    ]
    """<p>The type of the item that changed. The response includes this field only when <code>Scope</code> is <code>ITEM</code>.</p>"""
    changed_by: "capo_partnercentral_account.types.business_plan_history_change_actor.BusinessPlanHistoryChangeActor"
    """<p>Indicates who made the change: you (<code>PARTNER</code>) or AWS (<code>AWS</code>).</p>"""
    changed_at: "capo_partnercentral_account.types.date_time.DateTime"
    """<p>The date and time when the change was made, in ISO 8601 format (UTC).</p>"""
    changes: "capo_partnercentral_account.types.business_plan_history_attribute_change_list.BusinessPlanHistoryAttributeChangeList"
    """<p>The attributes that the change modified. An <code>UPDATE</code> entry lists only the attributes whose values changed.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: BusinessPlanHistoryEntry) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    import capo_partnercentral_account.types.business_plan_history_scope

    out["Scope"] = (
        capo_partnercentral_account.types.business_plan_history_scope.serialize_aws_json_1_0(
            value["scope"]
        )
    )
    import capo_partnercentral_account.types.business_plan_history_action

    out["Action"] = (
        capo_partnercentral_account.types.business_plan_history_action.serialize_aws_json_1_0(
            value["action"]
        )
    )
    out["PlanId"] = value["plan_id"]
    out["PlanArn"] = value["plan_arn"]
    if "plan_item_id" in value:
        out["PlanItemId"] = value["plan_item_id"]
    out["Catalog"] = value["catalog"]
    if "type" in value:
        import capo_partnercentral_account.types.business_plan_item_type

        out["Type"] = (
            capo_partnercentral_account.types.business_plan_item_type.serialize_aws_json_1_0(
                value["type"]
            )
        )
    import capo_partnercentral_account.types.business_plan_history_change_actor

    out["ChangedBy"] = (
        capo_partnercentral_account.types.business_plan_history_change_actor.serialize_aws_json_1_0(
            value["changed_by"]
        )
    )
    import capo_partnercentral_account.types.date_time

    out["ChangedAt"] = (
        capo_partnercentral_account.types.date_time.serialize_aws_json_1_0(
            value["changed_at"]
        )
    )
    import capo_partnercentral_account.types.business_plan_history_attribute_change_list

    out["Changes"] = (
        capo_partnercentral_account.types.business_plan_history_attribute_change_list.serialize_aws_json_1_0(
            value["changes"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> BusinessPlanHistoryEntry:
    out: BusinessPlanHistoryEntry = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("Scope") is not None:
        import capo_partnercentral_account.types.business_plan_history_scope

        out["scope"] = (
            capo_partnercentral_account.types.business_plan_history_scope.deserialize_aws_json_1_0(
                data["Scope"]
            )
        )
    else:
        import typing

        out["scope"] = typing.cast(
            "capo_partnercentral_account.types.business_plan_history_scope.BusinessPlanHistoryScope",
            "",
        )
    if data.get("Action") is not None:
        import capo_partnercentral_account.types.business_plan_history_action

        out["action"] = (
            capo_partnercentral_account.types.business_plan_history_action.deserialize_aws_json_1_0(
                data["Action"]
            )
        )
    else:
        import typing

        out["action"] = typing.cast(
            "capo_partnercentral_account.types.business_plan_history_action.BusinessPlanHistoryAction",
            "",
        )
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
    if data.get("ChangedBy") is not None:
        import capo_partnercentral_account.types.business_plan_history_change_actor

        out["changed_by"] = (
            capo_partnercentral_account.types.business_plan_history_change_actor.deserialize_aws_json_1_0(
                data["ChangedBy"]
            )
        )
    else:
        import typing

        out["changed_by"] = typing.cast(
            "capo_partnercentral_account.types.business_plan_history_change_actor.BusinessPlanHistoryChangeActor",
            "",
        )
    if data.get("ChangedAt") is not None:
        import capo_partnercentral_account.types.date_time

        out["changed_at"] = (
            capo_partnercentral_account.types.date_time.deserialize_aws_json_1_0(
                data["ChangedAt"]
            )
        )
    else:
        import datetime

        out["changed_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("Changes") is not None:
        import capo_partnercentral_account.types.business_plan_history_attribute_change_list

        out["changes"] = (
            capo_partnercentral_account.types.business_plan_history_attribute_change_list.deserialize_aws_json_1_0(
                data["Changes"]
            )
        )
    else:
        out["changes"] = []
    return out


def redact_sensitive(value: BusinessPlanHistoryEntry) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "changes" in value:
        import capo_partnercentral_account.types.business_plan_history_attribute_change_list

        out["changes"] = (
            capo_partnercentral_account.types.business_plan_history_attribute_change_list.redact_sensitive(
                value["changes"]
            )
        )
    return out
