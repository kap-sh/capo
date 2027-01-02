"""Generated from Smithy shape ``com.amazonaws.wafregional#SizeConstraints``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_waf_regional.types.size_constraint

SizeConstraints: TypeAlias = list[
    "capo_waf_regional.types.size_constraint.SizeConstraint"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SizeConstraints:
    import capo_waf_regional.types.size_constraint

    out: SizeConstraints = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_waf_regional.types.size_constraint._deserialize_aws_json_1_1(item)
        )
    return out
