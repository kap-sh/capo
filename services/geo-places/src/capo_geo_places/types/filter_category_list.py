"""Generated from Smithy shape ``com.amazonaws.geoplaces#FilterCategoryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_places.types.sensitive_string

FilterCategoryList: TypeAlias = list[
    "capo_geo_places.types.sensitive_string.SensitiveString"
]


# --- restJson1 ser/de ---
def _serialize_json(value: FilterCategoryList) -> list:
    return list(value)


def _redact_sensitive(value: FilterCategoryList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
