"""Generated from Smithy shape ``com.amazonaws.wafregional#RegexPatternStrings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_waf_regional.types.regex_pattern_string

RegexPatternStrings: TypeAlias = list[
    "capo_waf_regional.types.regex_pattern_string.RegexPatternString"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RegexPatternStrings:
    return [item for item in data if item is not None]
