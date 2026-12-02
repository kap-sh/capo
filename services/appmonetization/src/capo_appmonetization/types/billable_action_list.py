"""Generated from Smithy shape ``com.amazonaws.appmonetization#BillableActionList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.billable_action

BillableActionList: TypeAlias = list[
    "capo_appmonetization.types.billable_action.BillableAction"
]


# --- restJson1 ser/de ---
def serialize_json(value: BillableActionList) -> list:
    import capo_appmonetization.types.billable_action

    out: list = []
    for item in value:
        out.append(capo_appmonetization.types.billable_action.serialize_json(item))
    return out


def deserialize_json(data: list) -> BillableActionList:
    import capo_appmonetization.types.billable_action

    out: BillableActionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appmonetization.types.billable_action.deserialize_json(item))
    return out


def redact_sensitive(value: BillableActionList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
