"""Generated from Smithy shape ``com.amazonaws.personalizeruntime#ItemList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_personalize_runtime.types.predicted_item

ItemList: TypeAlias = list[
    "capo_personalize_runtime.types.predicted_item.PredictedItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ItemList:
    import capo_personalize_runtime.types.predicted_item

    out: ItemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_personalize_runtime.types.predicted_item._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: ItemList) -> list[Any]:
    import capo_personalize_runtime.types.predicted_item

    return [
        capo_personalize_runtime.types.predicted_item._redact_sensitive(item)
        for item in value
    ]
