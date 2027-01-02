"""Generated from Smithy shape ``com.amazonaws.wafregional#GeoMatchConstraints``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_waf_regional.types.geo_match_constraint

GeoMatchConstraints: TypeAlias = list[
    "capo_waf_regional.types.geo_match_constraint.GeoMatchConstraint"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> GeoMatchConstraints:
    import capo_waf_regional.types.geo_match_constraint

    out: GeoMatchConstraints = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_waf_regional.types.geo_match_constraint._deserialize_aws_json_1_1(item)
        )
    return out
