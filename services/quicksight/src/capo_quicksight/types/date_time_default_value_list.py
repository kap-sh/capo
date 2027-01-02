"""Generated from Smithy shape ``com.amazonaws.quicksight#DateTimeDefaultValueList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.sensitive_timestamp

DateTimeDefaultValueList: TypeAlias = list[
    "capo_quicksight.types.sensitive_timestamp.SensitiveTimestamp"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DateTimeDefaultValueList) -> list:
    import capo_quicksight.types.sensitive_timestamp

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.sensitive_timestamp._serialize_json(item))
    return out


def _deserialize_json(data: list) -> DateTimeDefaultValueList:
    import capo_quicksight.types.sensitive_timestamp

    out: DateTimeDefaultValueList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.sensitive_timestamp._deserialize_json(item))
    return out


def _redact_sensitive(value: DateTimeDefaultValueList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
