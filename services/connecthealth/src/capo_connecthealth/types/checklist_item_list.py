"""Generated from Smithy shape ``com.amazonaws.connecthealth#ChecklistItemList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_connecthealth.types.checklist_item

ChecklistItemList: TypeAlias = list[
    "capo_connecthealth.types.checklist_item.ChecklistItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ChecklistItemList:
    import capo_connecthealth.types.checklist_item

    out: ChecklistItemList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connecthealth.types.checklist_item._deserialize_json(item))
    return out


def _redact_sensitive(value: ChecklistItemList) -> list[Any]:
    import capo_connecthealth.types.checklist_item

    return [
        capo_connecthealth.types.checklist_item._redact_sensitive(item)
        for item in value
    ]
