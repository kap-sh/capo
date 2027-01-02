"""Generated from Smithy shape ``com.amazonaws.appmonetization#BillableActionList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.billable_action

BillableActionList: TypeAlias = list[
    "capo_appmonetization.types.billable_action.BillableAction"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BillableActionList) -> list:
    import capo_appmonetization.types.billable_action

    out: list = []
    for item in value:
        out.append(capo_appmonetization.types.billable_action._serialize_json(item))
    return out


def _redact_sensitive(value: BillableActionList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
