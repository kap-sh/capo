"""Generated from Smithy shape ``com.amazonaws.budgets#ActionHistories``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_budgets.types.action_history

ActionHistories: TypeAlias = list["capo_budgets.types.action_history.ActionHistory"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ActionHistories:
    import capo_budgets.types.action_history

    out: ActionHistories = []
    for item in data:
        if item is None:
            continue
        out.append(capo_budgets.types.action_history._deserialize_aws_json_1_1(item))
    return out


def _redact_sensitive(value: ActionHistories) -> list[Any]:
    import capo_budgets.types.action_history

    return [capo_budgets.types.action_history._redact_sensitive(item) for item in value]
