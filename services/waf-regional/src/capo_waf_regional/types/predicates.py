"""Generated from Smithy shape ``com.amazonaws.wafregional#Predicates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_waf_regional.types.predicate

Predicates: TypeAlias = list["capo_waf_regional.types.predicate.Predicate"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Predicates:
    import capo_waf_regional.types.predicate

    out: Predicates = []
    for item in data:
        if item is None:
            continue
        out.append(capo_waf_regional.types.predicate._deserialize_aws_json_1_1(item))
    return out
