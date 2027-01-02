"""Generated from Smithy shape ``com.amazonaws.wafv2#ApiPatternList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.api_pattern

ApiPatternList: TypeAlias = list["capo_wafv2.types.api_pattern.ApiPattern"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ApiPatternList:
    import capo_wafv2.types.api_pattern

    out: ApiPatternList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wafv2.types.api_pattern._deserialize_aws_json_1_1(item))
    return out
