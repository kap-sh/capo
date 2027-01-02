"""Generated from Smithy shape ``com.amazonaws.wafregional#SqlInjectionMatchTuples``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_waf_regional.types.sql_injection_match_tuple

SqlInjectionMatchTuples: TypeAlias = list[
    "capo_waf_regional.types.sql_injection_match_tuple.SqlInjectionMatchTuple"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SqlInjectionMatchTuples:
    import capo_waf_regional.types.sql_injection_match_tuple

    out: SqlInjectionMatchTuples = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_waf_regional.types.sql_injection_match_tuple._deserialize_aws_json_1_1(
                item
            )
        )
    return out
