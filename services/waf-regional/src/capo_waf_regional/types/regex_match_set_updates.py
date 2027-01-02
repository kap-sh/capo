"""Generated from Smithy shape ``com.amazonaws.wafregional#RegexMatchSetUpdates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_waf_regional.types.regex_match_set_update

RegexMatchSetUpdates: TypeAlias = list[
    "capo_waf_regional.types.regex_match_set_update.RegexMatchSetUpdate"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RegexMatchSetUpdates) -> list:
    import capo_waf_regional.types.regex_match_set_update

    out: list = []
    for item in value:
        out.append(
            capo_waf_regional.types.regex_match_set_update._serialize_aws_json_1_1(item)
        )
    return out
