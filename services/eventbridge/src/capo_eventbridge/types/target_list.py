"""Generated from Smithy shape ``com.amazonaws.eventbridge#TargetList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_eventbridge.types.target

TargetList: TypeAlias = list["capo_eventbridge.types.target.Target"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TargetList) -> list:
    import capo_eventbridge.types.target

    out: list = []
    for item in value:
        out.append(capo_eventbridge.types.target._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> TargetList:
    import capo_eventbridge.types.target

    out: TargetList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_eventbridge.types.target._deserialize_aws_json_1_1(item))
    return out


def _redact_sensitive(value: TargetList) -> list[Any]:
    import capo_eventbridge.types.target

    return [capo_eventbridge.types.target._redact_sensitive(item) for item in value]
