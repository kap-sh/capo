"""Generated from Smithy shape ``com.amazonaws.wafv2#ApiPatternFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.api_pattern_filter

ApiPatternFilterList: TypeAlias = list[
    "capo_wafv2.types.api_pattern_filter.ApiPatternFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ApiPatternFilterList) -> list:
    import capo_wafv2.types.api_pattern_filter

    out: list = []
    for item in value:
        out.append(capo_wafv2.types.api_pattern_filter._serialize_aws_json_1_1(item))
    return out
