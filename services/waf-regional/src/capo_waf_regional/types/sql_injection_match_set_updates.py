"""Generated from Smithy shape ``com.amazonaws.wafregional#SqlInjectionMatchSetUpdates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_waf_regional.types.sql_injection_match_set_update

SqlInjectionMatchSetUpdates: TypeAlias = list[
    "capo_waf_regional.types.sql_injection_match_set_update.SqlInjectionMatchSetUpdate"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SqlInjectionMatchSetUpdates) -> list:
    import capo_waf_regional.types.sql_injection_match_set_update

    out: list = []
    for item in value:
        out.append(
            capo_waf_regional.types.sql_injection_match_set_update._serialize_aws_json_1_1(
                item
            )
        )
    return out
