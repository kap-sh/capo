"""Generated from Smithy shape ``com.amazonaws.glue#SearchPropertyPredicates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.property_predicate

SearchPropertyPredicates: TypeAlias = list[
    "capo_glue.types.property_predicate.PropertyPredicate"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SearchPropertyPredicates) -> list:
    import capo_glue.types.property_predicate

    out: list = []
    for item in value:
        out.append(capo_glue.types.property_predicate._serialize_aws_json_1_1(item))
    return out
