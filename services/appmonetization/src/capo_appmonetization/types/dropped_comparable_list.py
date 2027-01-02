"""Generated from Smithy shape ``com.amazonaws.appmonetization#DroppedComparableList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.dropped_comparable

DroppedComparableList: TypeAlias = list[
    "capo_appmonetization.types.dropped_comparable.DroppedComparable"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DroppedComparableList:
    import capo_appmonetization.types.dropped_comparable

    out: DroppedComparableList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appmonetization.types.dropped_comparable._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: DroppedComparableList) -> list[Any]:
    import capo_appmonetization.types.dropped_comparable

    return [
        capo_appmonetization.types.dropped_comparable._redact_sensitive(item)
        for item in value
    ]
