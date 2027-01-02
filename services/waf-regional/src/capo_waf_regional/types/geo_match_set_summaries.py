"""Generated from Smithy shape ``com.amazonaws.wafregional#GeoMatchSetSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_waf_regional.types.geo_match_set_summary

GeoMatchSetSummaries: TypeAlias = list[
    "capo_waf_regional.types.geo_match_set_summary.GeoMatchSetSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> GeoMatchSetSummaries:
    import capo_waf_regional.types.geo_match_set_summary

    out: GeoMatchSetSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_waf_regional.types.geo_match_set_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
