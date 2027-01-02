"""Generated from Smithy shape ``com.amazonaws.wafv2#Labels``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.label

Labels: TypeAlias = list["capo_wafv2.types.label.Label"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Labels) -> list:
    import capo_wafv2.types.label

    out: list = []
    for item in value:
        out.append(capo_wafv2.types.label._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> Labels:
    import capo_wafv2.types.label

    out: Labels = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wafv2.types.label._deserialize_aws_json_1_1(item))
    return out
