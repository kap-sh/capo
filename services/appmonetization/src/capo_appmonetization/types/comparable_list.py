"""Generated from Smithy shape ``com.amazonaws.appmonetization#ComparableList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.comparable

ComparableList: TypeAlias = list["capo_appmonetization.types.comparable.Comparable"]


# --- restJson1 ser/de ---
def _serialize_json(value: ComparableList) -> list:
    import capo_appmonetization.types.comparable

    out: list = []
    for item in value:
        out.append(capo_appmonetization.types.comparable._serialize_json(item))
    return out


def _redact_sensitive(value: ComparableList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
