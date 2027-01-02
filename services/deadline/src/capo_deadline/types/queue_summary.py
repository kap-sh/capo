"""Generated from Smithy shape ``com.amazonaws.deadline#QueueSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.created_at
    import capo_deadline.types.created_by
    import capo_deadline.types.default_queue_budget_action
    import capo_deadline.types.farm_id
    import capo_deadline.types.queue_blocked_reason
    import capo_deadline.types.queue_id
    import capo_deadline.types.queue_status
    import capo_deadline.types.resource_name
    import capo_deadline.types.updated_at
    import capo_deadline.types.updated_by


class QueueSummary(TypedDict, closed=True):
    farm_id: "capo_deadline.types.farm_id.FarmId"
    """The farm ID."""
    queue_id: "capo_deadline.types.queue_id.QueueId"
    """The queue ID."""
    display_name: "capo_deadline.types.resource_name.ResourceName"
    """<p>The display name of the queue summary to update.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>"""
    status: "capo_deadline.types.queue_status.QueueStatus"
    """That status of the queue."""
    default_budget_action: (
        "capo_deadline.types.default_queue_budget_action.DefaultQueueBudgetAction"
    )
    """The default action taken on a queue summary if a budget wasn't configured."""
    blocked_reason: NotRequired[
        "capo_deadline.types.queue_blocked_reason.QueueBlockedReason"
    ]
    """The reason the queue is blocked, if applicable."""
    created_at: "capo_deadline.types.created_at.CreatedAt"
    """The date and time the resource was created."""
    created_by: "capo_deadline.types.created_by.CreatedBy"
    """The user or system that created this resource."""
    updated_at: NotRequired["capo_deadline.types.updated_at.UpdatedAt"]
    """The date and time the resource was updated."""
    updated_by: NotRequired["capo_deadline.types.updated_by.UpdatedBy"]
    """The user or system that updated this resource."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> QueueSummary:
    out: QueueSummary = {}  # type: ignore[typeddict-item]
    if data.get("farmId") is not None:
        out["farm_id"] = data["farmId"]
    else:
        out["farm_id"] = ""
    if data.get("queueId") is not None:
        out["queue_id"] = data["queueId"]
    else:
        out["queue_id"] = ""
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    else:
        out["display_name"] = ""
    if data.get("status") is not None:
        import capo_deadline.types.queue_status

        out["status"] = capo_deadline.types.queue_status._deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast("capo_deadline.types.queue_status.QueueStatus", "")
    if data.get("defaultBudgetAction") is not None:
        import capo_deadline.types.default_queue_budget_action

        out["default_budget_action"] = (
            capo_deadline.types.default_queue_budget_action._deserialize_json(
                data["defaultBudgetAction"]
            )
        )
    else:
        import typing

        out["default_budget_action"] = typing.cast(
            "capo_deadline.types.default_queue_budget_action.DefaultQueueBudgetAction",
            "",
        )
    if data.get("blockedReason") is not None:
        import capo_deadline.types.queue_blocked_reason

        out["blocked_reason"] = (
            capo_deadline.types.queue_blocked_reason._deserialize_json(
                data["blockedReason"]
            )
        )
    if data.get("createdAt") is not None:
        import capo_deadline.types.created_at

        out["created_at"] = capo_deadline.types.created_at._deserialize_json(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("createdBy") is not None:
        out["created_by"] = data["createdBy"]
    else:
        out["created_by"] = ""
    if data.get("updatedAt") is not None:
        import capo_deadline.types.updated_at

        out["updated_at"] = capo_deadline.types.updated_at._deserialize_json(
            data["updatedAt"]
        )
    if data.get("updatedBy") is not None:
        out["updated_by"] = data["updatedBy"]
    return out
