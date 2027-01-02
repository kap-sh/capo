"""Generated from Smithy shape ``com.amazonaws.wafv2#EventIncludeFieldList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.event_include_field

EventIncludeFieldList: TypeAlias = list[
    "capo_wafv2.types.event_include_field.EventIncludeField"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EventIncludeFieldList) -> list:
    import capo_wafv2.types.event_include_field

    out: list = []
    for item in value:
        out.append(capo_wafv2.types.event_include_field._serialize_aws_json_1_1(item))
    return out
