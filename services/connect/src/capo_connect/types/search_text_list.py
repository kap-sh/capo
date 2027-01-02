"""Generated from Smithy shape ``com.amazonaws.connect#SearchTextList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.search_text

SearchTextList: TypeAlias = list["capo_connect.types.search_text.SearchText"]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchTextList) -> list:
    return list(value)


def _redact_sensitive(value: SearchTextList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
