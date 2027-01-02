"""Generated from Smithy shape ``com.amazonaws.wafregional#XssMatchTuples``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_waf_regional.types.xss_match_tuple

XssMatchTuples: TypeAlias = list[
    "capo_waf_regional.types.xss_match_tuple.XssMatchTuple"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> XssMatchTuples:
    import capo_waf_regional.types.xss_match_tuple

    out: XssMatchTuples = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_waf_regional.types.xss_match_tuple._deserialize_aws_json_1_1(item)
        )
    return out
