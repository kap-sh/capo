"""Generated from Smithy shape ``com.amazonaws.wafv2#ApiPatternList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.api_pattern

ApiPatternList: TypeAlias = list["capo_wafv2.types.api_pattern.ApiPattern"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ApiPatternList) -> list:
    import capo_wafv2.types.api_pattern

    out: list = []
    for item in value:
        out.append(capo_wafv2.types.api_pattern.serialize_aws_json_1_1(item))
    return out


def deserialize_aws_json_1_1(data: list) -> ApiPatternList:
    import capo_wafv2.types.api_pattern

    out: ApiPatternList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wafv2.types.api_pattern.deserialize_aws_json_1_1(item))
    return out
