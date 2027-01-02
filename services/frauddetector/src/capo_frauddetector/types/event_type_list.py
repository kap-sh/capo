"""Generated from Smithy shape ``com.amazonaws.frauddetector#eventTypeList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.event_type

eventTypeList: TypeAlias = list["capo_frauddetector.types.event_type.EventType"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> eventTypeList:
    import capo_frauddetector.types.event_type

    out: eventTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_frauddetector.types.event_type._deserialize_aws_json_1_1(item))
    return out


def _redact_sensitive(value: eventTypeList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
