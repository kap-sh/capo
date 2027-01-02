"""Generated from Smithy shape ``com.amazonaws.deadline#CreateBudgetRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.budget_actions_to_add
    import capo_deadline.types.budget_schedule
    import capo_deadline.types.client_token
    import capo_deadline.types.consumed_usage_limit
    import capo_deadline.types.description
    import capo_deadline.types.farm_id
    import capo_deadline.types.resource_name
    import capo_deadline.types.tags
    import capo_deadline.types.usage_tracking_resource


class CreateBudgetRequest(TypedDict, closed=True):
    farm_id: "capo_deadline.types.farm_id.FarmId"
    """The farm ID to include in this budget."""
    display_name: "capo_deadline.types.resource_name.ResourceName"
    """<p>The display name of the budget.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>"""
    description: NotRequired["capo_deadline.types.description.Description"]
    """<p>The description of the budget.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>"""
    client_token: NotRequired["capo_deadline.types.client_token.ClientToken"]
    """The unique token which the server uses to recognize retries of the same request."""
    usage_tracking_resource: (
        "capo_deadline.types.usage_tracking_resource.UsageTrackingResource"
    )
    """The queue ID provided to this budget to track usage."""
    approximate_dollar_limit: (
        "capo_deadline.types.consumed_usage_limit.ConsumedUsageLimit"
    )
    """The dollar limit based on consumed usage."""
    actions: "capo_deadline.types.budget_actions_to_add.BudgetActionsToAdd"
    """The budget actions to specify what happens when the budget runs out."""
    schedule: "capo_deadline.types.budget_schedule.BudgetSchedule"
    """The schedule to associate with this budget."""
    tags: NotRequired["capo_deadline.types.tags.Tags"]
    """Each tag consists of a tag key and a tag value. Tag keys and values are both required, but tag values can be empty strings."""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateBudgetRequest) -> dict:
    out: dict = {}
    out["displayName"] = value["display_name"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_deadline.types.usage_tracking_resource

    out["usageTrackingResource"] = (
        capo_deadline.types.usage_tracking_resource._serialize_json(
            value["usage_tracking_resource"]
        )
    )
    out["approximateDollarLimit"] = (
        "NaN"
        if value["approximate_dollar_limit"] != value["approximate_dollar_limit"]
        else "Infinity"
        if value["approximate_dollar_limit"] == float("inf")
        else "-Infinity"
        if value["approximate_dollar_limit"] == float("-inf")
        else value["approximate_dollar_limit"]
    )
    import capo_deadline.types.budget_actions_to_add

    out["actions"] = capo_deadline.types.budget_actions_to_add._serialize_json(
        value["actions"]
    )
    import capo_deadline.types.budget_schedule

    out["schedule"] = capo_deadline.types.budget_schedule._serialize_json(
        value["schedule"]
    )
    if "tags" in value:
        import capo_deadline.types.tags

        out["tags"] = capo_deadline.types.tags._serialize_json(value["tags"])
    return out


def _redact_sensitive(value: CreateBudgetRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "actions" in value:
        import capo_deadline.types.budget_actions_to_add

        out["actions"] = capo_deadline.types.budget_actions_to_add._redact_sensitive(
            value["actions"]
        )
    return out
