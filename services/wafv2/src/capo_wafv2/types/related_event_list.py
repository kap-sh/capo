"""Generated from Smithy shape ``com.amazonaws.wafv2#RelatedEventList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.related_event

RelatedEventList: TypeAlias = list["capo_wafv2.types.related_event.RelatedEvent"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RelatedEventList:
    import capo_wafv2.types.related_event

    out: RelatedEventList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wafv2.types.related_event._deserialize_aws_json_1_1(item))
    return out
