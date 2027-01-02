"""Generated from Smithy shape ``com.amazonaws.wafregional#SizeConstraintSetUpdates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_waf_regional.types.size_constraint_set_update

SizeConstraintSetUpdates: TypeAlias = list[
    "capo_waf_regional.types.size_constraint_set_update.SizeConstraintSetUpdate"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SizeConstraintSetUpdates) -> list:
    import capo_waf_regional.types.size_constraint_set_update

    out: list = []
    for item in value:
        out.append(
            capo_waf_regional.types.size_constraint_set_update._serialize_aws_json_1_1(
                item
            )
        )
    return out
