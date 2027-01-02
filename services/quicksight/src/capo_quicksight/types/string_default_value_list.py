"""Generated from Smithy shape ``com.amazonaws.quicksight#StringDefaultValueList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.sensitive_string_object

StringDefaultValueList: TypeAlias = list[
    "capo_quicksight.types.sensitive_string_object.SensitiveStringObject"
]


# --- restJson1 ser/de ---
def _serialize_json(value: StringDefaultValueList) -> list:
    return list(value)


def _deserialize_json(data: list) -> StringDefaultValueList:
    return [item for item in data if item is not None]


def _redact_sensitive(value: StringDefaultValueList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
