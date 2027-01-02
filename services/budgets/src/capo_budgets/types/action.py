"""Generated from Smithy shape ``com.amazonaws.budgets#Action``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_budgets.errors import DeserializationError

if TYPE_CHECKING:
    import capo_budgets.types.action_id
    import capo_budgets.types.action_status
    import capo_budgets.types.action_threshold
    import capo_budgets.types.action_type
    import capo_budgets.types.approval_model
    import capo_budgets.types.budget_name
    import capo_budgets.types.definition
    import capo_budgets.types.notification_type
    import capo_budgets.types.role_arn
    import capo_budgets.types.subscribers


class Action(TypedDict, closed=True):
    action_id: "capo_budgets.types.action_id.ActionId"
    """<p>A system-generated universally unique identifier (UUID) for the action. </p>"""
    budget_name: "capo_budgets.types.budget_name.BudgetName"
    notification_type: "capo_budgets.types.notification_type.NotificationType"
    action_type: "capo_budgets.types.action_type.ActionType"
    """<p>The type of action. This defines the type of tasks that can be carried out by this action. This field also determines the format for definition. </p>"""
    action_threshold: "capo_budgets.types.action_threshold.ActionThreshold"
    """<p>The trigger threshold of the action. </p>"""
    definition: "capo_budgets.types.definition.Definition"
    """<p>Where you specify all of the type-specific parameters. </p>"""
    execution_role_arn: "capo_budgets.types.role_arn.RoleArn"
    """<p>The role passed for action execution and reversion. Roles and actions must be in the same account. </p>"""
    approval_model: "capo_budgets.types.approval_model.ApprovalModel"
    """<p>This specifies if the action needs manual or automatic approval. </p>"""
    status: "capo_budgets.types.action_status.ActionStatus"
    """<p>The status of the action. </p>"""
    subscribers: "capo_budgets.types.subscribers.Subscribers"


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Action:
    out: Action = {}  # type: ignore[typeddict-item]
    if data.get("ActionId") is not None:
        out["action_id"] = data["ActionId"]
    else:
        out["action_id"] = ""
    if data.get("BudgetName") is not None:
        out["budget_name"] = data["BudgetName"]
    else:
        out["budget_name"] = ""
    if data.get("NotificationType") is not None:
        import capo_budgets.types.notification_type

        out["notification_type"] = (
            capo_budgets.types.notification_type._deserialize_aws_json_1_1(
                data["NotificationType"]
            )
        )
    else:
        import typing

        out["notification_type"] = typing.cast(
            "capo_budgets.types.notification_type.NotificationType", ""
        )
    if data.get("ActionType") is not None:
        import capo_budgets.types.action_type

        out["action_type"] = capo_budgets.types.action_type._deserialize_aws_json_1_1(
            data["ActionType"]
        )
    else:
        import typing

        out["action_type"] = typing.cast(
            "capo_budgets.types.action_type.ActionType", ""
        )
    if data.get("ActionThreshold") is not None:
        import capo_budgets.types.action_threshold

        out["action_threshold"] = (
            capo_budgets.types.action_threshold._deserialize_aws_json_1_1(
                data["ActionThreshold"]
            )
        )
    else:
        raise DeserializationError("Action.action_threshold required")
    if data.get("Definition") is not None:
        import capo_budgets.types.definition

        out["definition"] = capo_budgets.types.definition._deserialize_aws_json_1_1(
            data["Definition"]
        )
    else:
        raise DeserializationError("Action.definition required")
    if data.get("ExecutionRoleArn") is not None:
        out["execution_role_arn"] = data["ExecutionRoleArn"]
    else:
        out["execution_role_arn"] = ""
    if data.get("ApprovalModel") is not None:
        import capo_budgets.types.approval_model

        out["approval_model"] = (
            capo_budgets.types.approval_model._deserialize_aws_json_1_1(
                data["ApprovalModel"]
            )
        )
    else:
        import typing

        out["approval_model"] = typing.cast(
            "capo_budgets.types.approval_model.ApprovalModel", ""
        )
    if data.get("Status") is not None:
        import capo_budgets.types.action_status

        out["status"] = capo_budgets.types.action_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast("capo_budgets.types.action_status.ActionStatus", "")
    if data.get("Subscribers") is not None:
        import capo_budgets.types.subscribers

        out["subscribers"] = capo_budgets.types.subscribers._deserialize_aws_json_1_1(
            data["Subscribers"]
        )
    else:
        out["subscribers"] = []
    return out


def _redact_sensitive(value: Action) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "subscribers" in value:
        import capo_budgets.types.subscribers

        out["subscribers"] = capo_budgets.types.subscribers._redact_sensitive(
            value["subscribers"]
        )
    return out
