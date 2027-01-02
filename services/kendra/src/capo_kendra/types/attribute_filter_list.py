"""Generated from Smithy shape ``com.amazonaws.kendra#AttributeFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.attribute_filter

AttributeFilterList: TypeAlias = list[
    "capo_kendra.types.attribute_filter.AttributeFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AttributeFilterList) -> list:
    import capo_kendra.types.attribute_filter

    out: list = []
    for item in value:
        out.append(capo_kendra.types.attribute_filter._serialize_aws_json_1_1(item))
    return out
