"""Generated from Smithy shape ``com.amazonaws.wafregional#RegexMatchTuples``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_waf_regional.types.regex_match_tuple

RegexMatchTuples: TypeAlias = list[
    "capo_waf_regional.types.regex_match_tuple.RegexMatchTuple"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RegexMatchTuples:
    import capo_waf_regional.types.regex_match_tuple

    out: RegexMatchTuples = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_waf_regional.types.regex_match_tuple._deserialize_aws_json_1_1(item)
        )
    return out
