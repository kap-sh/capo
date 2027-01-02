"""Generated from Smithy shape ``com.amazonaws.budgets#Actions``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_budgets.types.action

Actions: TypeAlias = list["capo_budgets.types.action.Action"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Actions:
    import capo_budgets.types.action

    out: Actions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_budgets.types.action._deserialize_aws_json_1_1(item))
    return out


def _redact_sensitive(value: Actions) -> list[Any]:
    import capo_budgets.types.action

    return [capo_budgets.types.action._redact_sensitive(item) for item in value]
