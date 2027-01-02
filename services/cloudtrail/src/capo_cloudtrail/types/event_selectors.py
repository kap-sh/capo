"""Generated from Smithy shape ``com.amazonaws.cloudtrail#EventSelectors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudtrail.types.event_selector

EventSelectors: TypeAlias = list["capo_cloudtrail.types.event_selector.EventSelector"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EventSelectors) -> list:
    import capo_cloudtrail.types.event_selector

    out: list = []
    for item in value:
        out.append(capo_cloudtrail.types.event_selector._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> EventSelectors:
    import capo_cloudtrail.types.event_selector

    out: EventSelectors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudtrail.types.event_selector._deserialize_aws_json_1_1(item))
    return out
