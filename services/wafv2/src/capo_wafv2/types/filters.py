"""Generated from Smithy shape ``com.amazonaws.wafv2#Filters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.filter

Filters: TypeAlias = list["capo_wafv2.types.filter.Filter"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Filters) -> list:
    import capo_wafv2.types.filter

    out: list = []
    for item in value:
        out.append(capo_wafv2.types.filter._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> Filters:
    import capo_wafv2.types.filter

    out: Filters = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wafv2.types.filter._deserialize_aws_json_1_1(item))
    return out
